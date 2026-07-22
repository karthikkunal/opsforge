# Feature-gap analysis

## glabflow strengths already present

- Async-native GitLab client.
- Broad REST and GraphQL coverage.
- CLI, analytics, compliance and audit functions.
- AI-agent-oriented tool definitions.
- Bulk Git operations and pipeline inspection.

## Missing orchestration features added by this pack

- Durable deployment jobs and job states.
- GitLab webhook normalization.
- Policy decisions and protected-environment approvals.
- Secure Debian Composer subprocess bridge.
- Recipe path validation.
- HMAC and webhook-token verification helpers.
- SQLite audit trail.
- Monorepo bootstrap scripts.
- Cross-project CI skeleton.

## Debian Composer strengths already present

- Declarative recipes.
- Package/system configuration.
- validation, hooks, state and rollback foundations.
- hardware-aware profiles.

## Remaining advanced roadmap

1. Signed recipes and trusted keyring.
2. Remote execution agent with mTLS.
3. Fleet inventory and drift detection.
4. GitLab environment approvals and deployment statuses.
5. Pipeline-generated execution plans as artifacts.
6. Web dashboard with live logs.
7. OPA/Rego policy engine.
8. SBOM and vulnerability scanning.
9. Canary and rolling deployment strategies.
10. Automatic rollback after failed verification.
11. Multi-tenant RBAC and OIDC.
12. NATS/Redis-backed queue for horizontal workers.
