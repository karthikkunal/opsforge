from __future__ import annotations
import asyncio,os
from dataclasses import asdict
from fastapi import FastAPI,HTTPException,WebSocket
from pydantic import BaseModel,Field
from .drift import detect_drift
from .fleet import FleetStore,Machine
from .store import JobStore
app=FastAPI(title="OpsForge Control Plane",version="0.2.0")
db=os.getenv("OPSFORGE_DB","opsforge.db"); jobs=JobStore(db); fleet=FleetStore(db)
class MachineIn(BaseModel):
    id:str; hostname:str; address:str; groups:list[str]=Field(default_factory=list); labels:dict[str,str]=Field(default_factory=dict); status:str="online"
@app.get("/health")
def health(): return {"status":"ok","version":"0.2.0"}
@app.get("/api/jobs/{job_id}")
def get_job(job_id:str):
    job=jobs.get(job_id)
    if not job: raise HTTPException(404,"job not found")
    return job
@app.get("/api/fleet")
def list_fleet(group:str|None=None): return fleet.list(group)
@app.post("/api/fleet")
def upsert_machine(m:MachineIn): fleet.upsert(Machine(**m.model_dump())); return {"ok":True}
@app.post("/api/drift")
def drift(payload:dict):
    r=detect_drift(payload.get("desired",{}),payload.get("actual",{})); return {"clean":r.clean,"desired_hash":r.desired_hash,"actual_hash":r.actual_hash,"findings":[asdict(f) for f in r.findings]}
@app.websocket("/ws/logs/{job_id}")
async def logs(ws:WebSocket,job_id:str):
    await ws.accept(); last=""
    try:
        while True:
            job=jobs.get(job_id)
            if not job: await ws.send_json({"error":"not found"}); return
            current=str(job.get("output",""))+str(job.get("error",""))
            if current!=last: await ws.send_json({"job_id":job_id,"state":job["state"],"output":current}); last=current
            if job["state"] in {"succeeded","failed","cancelled"}: return
            await asyncio.sleep(1)
    finally: await ws.close()
