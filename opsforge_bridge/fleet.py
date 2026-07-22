from __future__ import annotations
import json,sqlite3
from contextlib import contextmanager
from dataclasses import dataclass,field
from pathlib import Path
@dataclass(slots=True)
class Machine:
    id:str; hostname:str; address:str; groups:list[str]=field(default_factory=list); labels:dict[str,str]=field(default_factory=dict); status:str="unknown"; desired_recipe:str=""; current_recipe_hash:str=""
class FleetStore:
    def __init__(self,path:str|Path="opsforge.db"): self.path=str(path); self._init()
    @contextmanager
    def db(self):
        c=sqlite3.connect(self.path); c.row_factory=sqlite3.Row
        try: yield c; c.commit()
        finally: c.close()
    def _init(self):
        with self.db() as c: c.execute("CREATE TABLE IF NOT EXISTS machines(id TEXT PRIMARY KEY,hostname TEXT,address TEXT,groups_json TEXT,labels_json TEXT,status TEXT,desired_recipe TEXT,current_recipe_hash TEXT,last_seen TEXT DEFAULT CURRENT_TIMESTAMP)")
    def upsert(self,m:Machine):
        with self.db() as c: c.execute("INSERT INTO machines VALUES(?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP) ON CONFLICT(id) DO UPDATE SET hostname=excluded.hostname,address=excluded.address,groups_json=excluded.groups_json,labels_json=excluded.labels_json,status=excluded.status,desired_recipe=excluded.desired_recipe,current_recipe_hash=excluded.current_recipe_hash,last_seen=CURRENT_TIMESTAMP",(m.id,m.hostname,m.address,json.dumps(m.groups),json.dumps(m.labels),m.status,m.desired_recipe,m.current_recipe_hash))
    def list(self,group:str|None=None)->list[dict]:
        with self.db() as c: rows=c.execute("SELECT * FROM machines ORDER BY hostname").fetchall()
        out=[]
        for r in rows:
            d=dict(r); d["groups"]=json.loads(d.pop("groups_json")); d["labels"]=json.loads(d.pop("labels_json"))
            if group is None or group in d["groups"]: out.append(d)
        return out
