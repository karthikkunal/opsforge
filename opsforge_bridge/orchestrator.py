from __future__ import annotations

from pathlib import Path

from .composer import ComposerRunner
from .models import DeploymentRequest, JobState
from .policy import evaluate
from .store import JobStore


class Orchestrator:
    def __init__(self, store: JobStore, runner: ComposerRunner) -> None:
        self.store = store
        self.runner = runner

    async def submit(self, request: DeploymentRequest, checkout_root: str | Path) -> str:
        decision = evaluate(request)
        if not decision.allowed:
            raise ValueError("; ".join(decision.reasons))

        state = JobState.APPROVAL_REQUIRED if decision.approval_required else JobState.QUEUED
        job_id = self.store.create(request, state)
        if state is JobState.QUEUED:
            await self.execute(job_id, request, checkout_root)
        return job_id

    async def execute(self, job_id: str, request: DeploymentRequest, checkout_root: str | Path) -> None:
        self.store.update(job_id, JobState.RUNNING)
        recipe = Path(checkout_root) / request.recipe_path
        try:
            result = await self.runner.run(recipe, dry_run=True, variables=request.variables)
        except Exception as exc:
            self.store.update(job_id, JobState.FAILED, error=str(exc))
            return

        state = JobState.SUCCEEDED if result.returncode == 0 else JobState.FAILED
        self.store.update(job_id, state, output=result.stdout, error=result.stderr)
