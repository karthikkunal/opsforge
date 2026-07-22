from __future__ import annotations

from pathlib import PurePosixPath

from .models import DeploymentRequest, PolicyDecision


PROTECTED_ENVIRONMENTS = {"production", "prod"}
ALLOWED_RECIPE_SUFFIXES = {".yaml", ".yml"}


def evaluate(request: DeploymentRequest) -> PolicyDecision:
    reasons: list[str] = []
    path = PurePosixPath(request.recipe_path)

    if path.suffix.lower() not in ALLOWED_RECIPE_SUFFIXES:
        reasons.append("Recipe must be a YAML file")
    if path.is_absolute() or ".." in path.parts:
        reasons.append("Recipe path must stay inside the repository")
    if not request.ref:
        reasons.append("Git reference is required")
    if not request.project_id:
        reasons.append("GitLab project ID is required")

    approval_required = request.environment.lower() in PROTECTED_ENVIRONMENTS
    return PolicyDecision(
        allowed=not reasons,
        approval_required=approval_required,
        reasons=reasons,
        metadata={"protected_environment": approval_required},
    )
