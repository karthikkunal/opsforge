from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class JobState(StrEnum):
    QUEUED = "queued"
    APPROVAL_REQUIRED = "approval_required"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass(slots=True)
class DeploymentRequest:
    project_id: str
    ref: str
    recipe_path: str
    environment: str
    actor: str
    commit_sha: str = ""
    variables: dict[str, str] = field(default_factory=dict)


@dataclass(slots=True)
class ExecutionResult:
    returncode: int
    stdout: str
    stderr: str
    command: list[str]


@dataclass(slots=True)
class PolicyDecision:
    allowed: bool
    approval_required: bool
    reasons: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
