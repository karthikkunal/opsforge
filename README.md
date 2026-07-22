# OpsForge Integration Pack

OpsForge combines:

- **glabflow**: async GitLab automation, GraphQL/REST operations and compliance.
- **Debian Composer**: declarative Debian/Ubuntu workstation and server composition.

This pack adds the missing orchestration layer without copying either upstream codebase.

## Target monorepo

```text
opsforge/
├── services/glabflow/          # cloned glabflow repository
├── services/debian-composer/   # cloned Debian Composer repository
├── opsforge_bridge/            # this pack
├── config/
├── docs/
├── tests/
└── docker-compose.yml
```

## Windows PowerShell setup

Clone both repositories first, then extract this ZIP beside them and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\create-monorepo.ps1 `
  -GlabflowPath "C:\Users\v-chkarthik\glabflow" `
  -ComposerPath "C:\Users\v-chkarthik\debian-composer"
```

Then:

```powershell
cd .\opsforge
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[dev]
pytest
python -m opsforge_bridge.cli doctor
```

See `docs/ARCHITECTURE.md` and `docs/FEATURE-GAP.md`.
