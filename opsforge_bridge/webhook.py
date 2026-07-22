from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from .models import DeploymentRequest


@dataclass(slots=True)
class ParsedWebhook:
    event: str
    request: DeploymentRequest | None


def parse_gitlab_webhook(headers: dict[str, str], body: bytes) -> ParsedWebhook:
    event = headers.get("X-Gitlab-Event", headers.get("x-gitlab-event", "unknown"))
    payload: dict[str, Any] = json.loads(body.decode("utf-8"))

    if event not in {"Push Hook", "Pipeline Hook"}:
        return ParsedWebhook(event=event, request=None)

    project = payload.get("project") or {}
    attrs = payload.get("object_attributes") or {}
    ref = payload.get("ref") or attrs.get("ref") or ""
    sha = payload.get("checkout_sha") or attrs.get("sha") or ""
    actor = (payload.get("user_name") or payload.get("user_username") or "gitlab")

    request = DeploymentRequest(
        project_id=str(project.get("id", "")),
        ref=str(ref).removeprefix("refs/heads/"),
        recipe_path="recipes/default.yaml",
        environment=str(attrs.get("environment", "development")),
        actor=str(actor),
        commit_sha=str(sha),
    )
    return ParsedWebhook(event=event, request=request)
