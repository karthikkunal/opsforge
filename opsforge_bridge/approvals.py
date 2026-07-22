from dataclasses import dataclass
from .gitlab_adapter import GitLabAdapter
@dataclass(slots=True)
class ApprovalResult: approved:bool; approvals:int; required:int; sha_matches:bool; reason:str=""
class MergeRequestApprovalGate:
    def __init__(self,adapter:GitLabAdapter,required:int=1): self.adapter=adapter; self.required=required
    async def evaluate(self,project_id:str,mr_iid:int,expected_sha:str)->ApprovalResult:
        mr=await self.adapter.get_merge_request(project_id,mr_iid); data=await self.adapter.get_merge_request_approvals(project_id,mr_iid)
        count=len(data.get("approved_by",[])); sha=str(mr.get("sha") or mr.get("diff_refs",{}).get("head_sha","")); matches=sha==expected_sha; ok=count>=self.required and matches
        return ApprovalResult(ok,count,self.required,matches,"" if ok else "approval or exact commit SHA requirement not met")
