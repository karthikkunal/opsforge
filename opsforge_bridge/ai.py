from __future__ import annotations
import json,uuid
from dataclasses import asdict,dataclass
from pathlib import Path
import httpx
@dataclass(slots=True)
class RecipeProposal: id:str; prompt:str; recipe:dict; status:str="pending_human_approval"; reviewer:str=""
class ProposalStore:
    def __init__(self,path="proposals"): self.path=Path(path); self.path.mkdir(parents=True,exist_ok=True)
    def save(self,p:RecipeProposal): (self.path/f"{p.id}.json").write_text(json.dumps(asdict(p),indent=2))
    def get(self,id:str)->RecipeProposal: return RecipeProposal(**json.loads((self.path/f"{id}.json").read_text()))
class OllamaRecipeGenerator:
    def __init__(self,url="http://ollama:11434",model="qwen2.5-coder:7b"): self.url=url.rstrip("/"); self.model=model
    async def propose(self,prompt:str)->RecipeProposal:
        guard="Return only JSON for a Debian Composer recipe. Never include commands that download and execute remote scripts."
        async with httpx.AsyncClient(timeout=120) as c:
            r=await c.post(f"{self.url}/api/generate",json={"model":self.model,"prompt":guard+"\n"+prompt,"format":"json","stream":False}); r.raise_for_status(); recipe=json.loads(r.json()["response"])
        return RecipeProposal(str(uuid.uuid4()),prompt,recipe)
def approve(proposal:RecipeProposal,reviewer:str)->RecipeProposal:
    if not reviewer.strip(): raise ValueError("reviewer required")
    proposal.status="approved"; proposal.reviewer=reviewer; return proposal
