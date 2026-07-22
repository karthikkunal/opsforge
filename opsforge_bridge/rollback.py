from __future__ import annotations
from dataclasses import dataclass
from .composer import ComposerRunner
@dataclass(slots=True)
class Verification: ok:bool; checks:list[dict]
class RollbackController:
    def __init__(self,runner:ComposerRunner): self.runner=runner
    async def verify_or_rollback(self,transaction_id:str,checks:list[list[str]])->Verification:
        results=[]
        for cmd in checks:
            result=await self.runner.run_command(cmd); results.append({"command":cmd,"returncode":result.returncode,"stdout":result.stdout,"stderr":result.stderr})
            if result.returncode!=0:
                await self.runner.run_command([self.runner.binary,"rollback","--transaction",transaction_id]); return Verification(False,results)
        return Verification(True,results)
