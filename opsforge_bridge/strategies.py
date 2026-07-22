from __future__ import annotations
import asyncio,math
from dataclasses import dataclass
from typing import Awaitable,Callable
@dataclass(slots=True)
class RolloutResult: succeeded:list[str]; failed:list[str]; halted:bool
async def rolling_deploy(machine_ids:list[str],deploy:Callable[[str],Awaitable[bool]],batch_size:int=1,max_failures:int=0)->RolloutResult:
    ok=[]; bad=[]
    for i in range(0,len(machine_ids),max(1,batch_size)):
        batch=machine_ids[i:i+batch_size]; results=await asyncio.gather(*(deploy(x) for x in batch),return_exceptions=True)
        for mid,res in zip(batch,results): (ok if res is True else bad).append(mid)
        if len(bad)>max_failures: return RolloutResult(ok,bad,True)
    return RolloutResult(ok,bad,False)
async def canary_deploy(machine_ids:list[str],deploy:Callable[[str],Awaitable[bool]],canary_percent:int=10,batch_size:int=5)->RolloutResult:
    n=max(1,math.ceil(len(machine_ids)*canary_percent/100)); first=await rolling_deploy(machine_ids[:n],deploy,n,0)
    if first.failed:return first
    rest=await rolling_deploy(machine_ids[n:],deploy,batch_size,0); return RolloutResult(first.succeeded+rest.succeeded,rest.failed,rest.halted)
