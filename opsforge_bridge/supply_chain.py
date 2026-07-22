from __future__ import annotations
import asyncio,json
from dataclasses import dataclass
@dataclass(slots=True)
class ToolResult: command:list[str]; returncode:int; data:dict|list|None; stdout:str; stderr:str
async def _run(command:list[str])->ToolResult:
    p=await asyncio.create_subprocess_exec(*command,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE); out,err=await p.communicate(); text=out.decode(errors="replace")
    try:data=json.loads(text) if text.strip() else None
    except json.JSONDecodeError:data=None
    return ToolResult(command,p.returncode,data,text,err.decode(errors="replace"))
async def generate_sbom(target:str,output:str="sbom.cdx.json",syft:str="syft")->ToolResult: return await _run([syft,target,"-o",f"cyclonedx-json={output}"])
async def scan_vulnerabilities(target:str,scanner:str="trivy")->ToolResult:
    return await _run(["grype",target,"-o","json"] if scanner=="grype" else ["trivy","fs","--format","json","--quiet",target])
def vulnerability_summary(result:ToolResult)->dict:
    critical=high=total=0
    if isinstance(result.data,dict):
        for section in result.data.get("Results",[]):
            for v in section.get("Vulnerabilities") or []:
                total+=1; sev=str(v.get("Severity","")).upper(); critical+=sev=="CRITICAL"; high+=sev=="HIGH"
    return {"critical":critical,"high":high,"total":total,"tool_ok":result.returncode==0}
