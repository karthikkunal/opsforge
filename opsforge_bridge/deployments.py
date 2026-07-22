from dataclasses import dataclass
from .gitlab_adapter import GitLabAdapter
@dataclass(slots=True)
class DeploymentReporter:
    adapter:GitLabAdapter
    async def started(self,project_id:str,environment:str,sha:str,ref:str)->dict: return await self.adapter.create_deployment(project_id,environment,sha,ref,"running")
    async def finished(self,project_id:str,deployment_id:int,success:bool)->dict: return await self.adapter.update_deployment(project_id,deployment_id,"success" if success else "failed")
