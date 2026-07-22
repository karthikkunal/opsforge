from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(slots=True)
class GitLabArtifact:
    project_id: str
    ref: str
    local_path: Path


class GlabflowAdapter:
    """Thin adapter to keep OpsForge isolated from glabflow API changes."""

    def __init__(self, client: Any) -> None:
        self.client = client

    async def fetch_file(self, project_id: str, ref: str, file_path: str, destination: Path) -> Path:
        destination.parent.mkdir(parents=True, exist_ok=True)
        # glabflow API signatures may evolve. Keep this call in one adapter.
        data = await self.client.projects.repository_files.raw(
            project_id=project_id,
            file_path=file_path,
            ref=ref,
        )
        payload = data if isinstance(data, bytes) else bytes(data)
        destination.write_bytes(payload)
        return destination

    async def get_merge_request(self, project_id: str, mr_iid: int) -> dict[str, Any]:
        return await self.client.merge_requests.get(project_id=project_id, merge_request_iid=mr_iid)

    async def get_merge_request_approvals(self, project_id: str, mr_iid: int) -> dict[str, Any]:
        return await self.client.merge_requests.approvals(project_id=project_id, merge_request_iid=mr_iid)

    async def create_deployment(self, project_id: str, environment: str, sha: str, ref: str, status: str) -> dict[str, Any]:
        return await self.client.deployments.create(project_id=project_id, environment=environment, sha=sha, ref=ref, status=status)

    async def update_deployment(self, project_id: str, deployment_id: int, status: str) -> dict[str, Any]:
        return await self.client.deployments.update(project_id=project_id, deployment_id=deployment_id, status=status)

GitLabAdapter = GlabflowAdapter
