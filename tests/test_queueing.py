import pytest
from opsforge_bridge.queueing import MemoryQueue
@pytest.mark.asyncio
async def test_memory_queue():
    q=MemoryQueue(); await q.publish('jobs',{'id':1}); g=q.consume('jobs'); assert (await anext(g))['id']==1
