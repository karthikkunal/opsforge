from __future__ import annotations
import httpx
class OPAClient:
    def __init__(self,url:str="http://opa:8181",package:str="opsforge/deploy"): self.url=url.rstrip("/"); self.package=package.strip("/")
    async def evaluate(self,input_data:dict)->dict:
        async with httpx.AsyncClient(timeout=10) as c:
            r=await c.post(f"{self.url}/v1/data/{self.package}",json={"input":input_data}); r.raise_for_status(); return r.json().get("result",{})
