from __future__ import annotations
import base64, hashlib, json
from dataclasses import dataclass
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
@dataclass(slots=True)
class SignatureEnvelope: algorithm:str; key_id:str; signature:str
def canonical_bytes(payload:object)->bytes: return json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def key_id(public:Ed25519PublicKey)->str:
    raw=public.public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw); return hashlib.sha256(raw).hexdigest()[:16]
def generate_keypair(private_path:str|Path,public_path:str|Path)->str:
    private=Ed25519PrivateKey.generate(); public=private.public_key()
    Path(private_path).write_bytes(private.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
    Path(public_path).write_bytes(public.public_bytes(serialization.Encoding.PEM,serialization.PublicFormat.SubjectPublicKeyInfo)); return key_id(public)
def sign_payload(payload:object,private_path:str|Path)->SignatureEnvelope:
    private=serialization.load_pem_private_key(Path(private_path).read_bytes(),password=None)
    if not isinstance(private,Ed25519PrivateKey): raise TypeError("Ed25519 key required")
    return SignatureEnvelope("ed25519",key_id(private.public_key()),base64.b64encode(private.sign(canonical_bytes(payload))).decode())
def verify_payload(payload:object,envelope:SignatureEnvelope,public_path:str|Path)->bool:
    public=serialization.load_pem_public_key(Path(public_path).read_bytes())
    if not isinstance(public,Ed25519PublicKey) or envelope.algorithm!="ed25519" or key_id(public)!=envelope.key_id: return False
    try: public.verify(base64.b64decode(envelope.signature),canonical_bytes(payload)); return True
    except Exception: return False
class TrustStore:
    def __init__(self,directory:str|Path): self.directory=Path(directory); self.directory.mkdir(parents=True,exist_ok=True)
    def add(self,public_key:str|Path)->str:
        public=serialization.load_pem_public_key(Path(public_key).read_bytes()); kid=key_id(public); (self.directory/f"{kid}.pem").write_bytes(Path(public_key).read_bytes()); return kid
    def resolve(self,kid:str)->Path|None:
        p=self.directory/f"{kid}.pem"; return p if p.exists() else None
    def revoke(self,kid:str)->None:
        p=self.resolve(kid)
        if p: p.rename(self.directory/f"{kid}.revoked")
