# OpsForge v2 Advanced Feature Pack

Drop-in upgrade pack for the OpsForge monorepo combining glabflow and Debian Composer.

Read `docs/V2-FEATURES.md` and `docs/INTEGRATION-V2.md` first. This package contains source code, tests, configuration examples, OPA policy, Docker services and a dashboard starter. It intentionally does not include private keys, tokens or production certificates.



## Added capabilities

- Ed25519 recipe signing and trusted key management
- GitLab merge-request approval gates
- GitLab deployment and environment status integration
- Remote Linux agents with mutual TLS
- Fleet inventory, labels, and machine groups
- Configuration drift detection
- Automatic rollback after failed verification
- OPA/Rego policy evaluation
- SBOM generation with Syft
- Vulnerability scanning with Trivy and Grype
- Canary and rolling deployment strategies
- Redis and NATS-backed job queues
- OIDC authentication and role-based access control
- FastAPI control-plane API
- WebSocket live deployment logs
- Starter web dashboard
- AI-assisted recipe generation with mandatory human approval
- Docker Compose development stack
- Tests and architecture documentation

## Validation

- Python environment created successfully
- Feature branch pushed successfully
- Repository structure integrated into the OpsForge monorepo

## Follow-up work

- Configure production OIDC provider
- Provision certificate authority and agent certificates
- Add GitLab access credentials
- Deploy Linux test agents
- Install Syft, Trivy, Grype, and OPA
- Run end-to-end deployment tests
