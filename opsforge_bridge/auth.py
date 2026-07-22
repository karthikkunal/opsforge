from __future__ import annotations
from dataclasses import dataclass
import httpx
from jose import jwt
@dataclass(slots=True)
class Principal: subject:str; roles:set[str]; claims:dict
class OIDCVerifier:
    def __init__(self,issuer:str,audience:str): self.issuer=issuer.rstrip("/"); self.audience=audience; self._jwks=None
    async def verify(self,token:str)->Principal:
        if self._jwks is None:
            async with httpx.AsyncClient(timeout=10) as c:
                cfg=(await c.get(f"{self.issuer}/.well-known/openid-configuration")).json(); self._jwks=(await c.get(cfg["jwks_uri"])).json()
        claims=jwt.decode(token,self._jwks,algorithms=["RS256","ES256"],audience=self.audience,issuer=self.issuer); roles=set(claims.get("roles",[]))|set(claims.get("realm_access",{}).get("roles",[])); return Principal(claims["sub"],roles,claims)
def require_roles(principal:Principal,*roles:str):
    missing=set(roles)-principal.roles
    if missing: raise PermissionError(f"missing roles: {sorted(missing)}")
