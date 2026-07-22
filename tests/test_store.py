from opsforge_bridge.models import DeploymentRequest, JobState
from opsforge_bridge.store import JobStore


def test_job_lifecycle(tmp_path):
    store = JobStore(tmp_path / "jobs.db")
    req = DeploymentRequest("1", "main", "recipes/a.yaml", "dev", "tester")
    job_id = store.create(req, JobState.QUEUED)
    store.update(job_id, JobState.SUCCEEDED, output="ok")
    job = store.get(job_id)
    assert job is not None
    assert job["state"] == "succeeded"
    assert job["output"] == "ok"
