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
