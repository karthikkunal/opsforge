from opsforge_bridge.models import DeploymentRequest
from opsforge_bridge.policy import evaluate


def request(**overrides):
    values = dict(
        project_id="1",
        ref="main",
        recipe_path="recipes/base.yaml",
        environment="development",
        actor="tester",
    )
    values.update(overrides)
    return DeploymentRequest(**values)


def test_development_is_allowed_without_approval():
    decision = evaluate(request())
    assert decision.allowed
    assert not decision.approval_required


def test_production_requires_approval():
    decision = evaluate(request(environment="production"))
    assert decision.allowed
    assert decision.approval_required


def test_path_traversal_is_rejected():
    decision = evaluate(request(recipe_path="../secret.yaml"))
    assert not decision.allowed
