import pytest
from opsforge_bridge.strategies import canary_deploy,rolling_deploy
@pytest.mark.asyncio
async def test_canary_halts():
    async def deploy(mid): return mid!='a'
    r=await canary_deploy(['a','b','c'],deploy); assert r.halted and r.failed==['a']
@pytest.mark.asyncio
async def test_rolling():
    async def deploy(mid): return True
    r=await rolling_deploy(['a','b'],deploy); assert r.succeeded==['a','b']
