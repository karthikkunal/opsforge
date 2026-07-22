from __future__ import annotations
import asyncio,json
from abc import ABC,abstractmethod
class QueueBackend(ABC):
    @abstractmethod
    async def publish(self,subject:str,payload:dict)->None: ...
    @abstractmethod
    async def consume(self,subject:str): ...
class MemoryQueue(QueueBackend):
    def __init__(self): self.queues={}
    def _q(self,s): return self.queues.setdefault(s,asyncio.Queue())
    async def publish(self,subject,payload): await self._q(subject).put(payload)
    async def consume(self,subject):
        while True: yield await self._q(subject).get()
class RedisQueue(QueueBackend):
    def __init__(self,url="redis://localhost:6379/0"): self.url=url
    async def publish(self,subject,payload):
        from redis.asyncio import from_url
        r=from_url(self.url); await r.rpush(subject,json.dumps(payload)); await r.aclose()
    async def consume(self,subject):
        from redis.asyncio import from_url
        r=from_url(self.url)
        try:
            while True:
                _,item=await r.blpop(subject); yield json.loads(item)
        finally: await r.aclose()
class NATSQueue(QueueBackend):
    def __init__(self,url="nats://localhost:4222"): self.url=url
    async def publish(self,subject,payload):
        import nats
        nc=await nats.connect(self.url); await nc.publish(subject,json.dumps(payload).encode()); await nc.drain()
    async def consume(self,subject):
        import nats
        nc=await nats.connect(self.url); sub=await nc.subscribe(subject)
        try:
            async for msg in sub.messages: yield json.loads(msg.data)
        finally: await nc.drain()
