from __future__ import annotations
import hashlib,json
from dataclasses import dataclass,field
from typing import Any
@dataclass(slots=True)
class DriftFinding: resource:str; expected:Any; actual:Any; severity:str="medium"; remediable:bool=True
@dataclass(slots=True)
class DriftReport: clean:bool; desired_hash:str; actual_hash:str; findings:list[DriftFinding]=field(default_factory=list)
def stable_hash(v:object)->str: return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def detect_drift(desired:dict,actual:dict)->DriftReport:
    findings=[DriftFinding(k,v,actual.get(k),"high" if k in {"firewall","ssh","users"} else "medium") for k,v in desired.items() if actual.get(k)!=v]
    return DriftReport(not findings,stable_hash(desired),stable_hash(actual),findings)
