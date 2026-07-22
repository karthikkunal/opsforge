from __future__ import annotations
import asyncio,json,ssl
from dataclasses import dataclass
from typing import Awaitable,Callable
@dataclass(slots=True)
class AgentHello: agent_id:str; hostname:str; groups:list[str]; labels:dict[str,str]; version:str="0.2.0"
class MTLSConfig:
    def __init__(self,ca:str,cert:str,key:str): self.ca=ca; self.cert=cert; self.key=key
    def server_context(self):
        c=ssl.create_default_context(ssl.Purpose.CLIENT_AUTH); c.load_cert_chain(self.cert,self.key); c.load_verify_locations(self.ca); c.verify_mode=ssl.CERT_REQUIRED; return c
    def client_context(self):
        c=ssl.create_default_context(ssl.Purpose.SERVER_AUTH,cafile=self.ca); c.load_cert_chain(self.cert,self.key); return c
class AgentServer:
    def __init__(self,host:str,port:int,tls:MTLSConfig,handler:Callable[[dict],Awaitable[dict]]): self.host=host; self.port=port; self.tls=tls; self.handler=handler
    async def serve(self):
        async def on_client(reader,writer):
            try:
                while line:=await reader.readline():
                    writer.write((json.dumps(await self.handler(json.loads(line)))+"\n").encode()); await writer.drain()
            finally: writer.close(); await writer.wait_closed()
        return await asyncio.start_server(on_client,self.host,self.port,ssl=self.tls.server_context())
async def agent_request(host:str,port:int,tls:MTLSConfig,message:dict)->dict:
    r,w=await asyncio.open_connection(host,port,ssl=tls.client_context(),server_hostname=host); w.write((json.dumps(message)+"\n").encode()); await w.drain(); result=json.loads(await r.readline()); w.close(); await w.wait_closed(); return result
