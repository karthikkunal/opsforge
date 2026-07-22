# OpsForge v2

This pack implements the requested advanced foundation:

- Ed25519 signed recipes, trusted key storage and revocation.
- GitLab merge-request approval plus exact commit-SHA gates.
- GitLab deployment/environment status reporting adapters.
- Remote Linux agent protocol protected with mutual TLS.
- SQLite fleet inventory, groups, labels and desired recipe state.
- Desired-versus-actual configuration drift reports.
- Verification-triggered Debian Composer rollback.
- OPA/Rego deployment policy client and default policy.
- CycloneDX SBOM generation through Syft.
- Trivy or Grype vulnerability scanning wrappers and severity summaries.
- Canary and rolling deployment algorithms with failure halting.
- Redis, NATS and in-memory queue implementations.
- OIDC token verification and RBAC helpers.
- FastAPI control plane, fleet APIs and WebSocket live logs.
- Local Ollama recipe proposals that remain blocked pending named human approval.

The code is an integration-ready foundation. External tools and production PKI must be installed and configured before deployment.
