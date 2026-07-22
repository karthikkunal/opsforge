# Integration

Copy this pack over the existing OpsForge monorepo, preserving `services/glabflow` and `services/debian-composer`.

```powershell
Copy-Item "$HOME\Downloads\opsforge-v2-feature-pack\*" "$HOME\opsforge" -Recurse -Force
cd "$HOME\opsforge"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev,queues]"
pytest -q
```

Run the stack:

```powershell
docker compose up --build
```

Required host or agent tools: Debian Composer, Syft, and either Trivy or Grype. Production mTLS requires your own CA, server certificate and per-agent client certificates. OIDC requires a registered application with a stable issuer and audience.

Recommended production gate order:

1. Validate and verify the recipe signature.
2. Generate an SBOM and run vulnerability scanning.
3. Require GitLab MR approvals and exact head SHA.
4. Evaluate OPA policy.
5. Deploy to a canary group.
6. Verify health and automatically roll back failures.
7. Continue in rolling batches.
8. Update GitLab deployment status and retain audit evidence.
