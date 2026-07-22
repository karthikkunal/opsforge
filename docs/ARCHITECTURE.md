# OpsForge Architecture

## Product name

**OpsForge** — GitLab-driven secure Linux composition and fleet automation.

## Components

1. `services/glabflow`: GitLab API, GraphQL, REST, analytics, compliance and bulk operations.
2. `services/debian-composer`: local declarative package/system configuration engine.
3. `opsforge_bridge`: durable orchestration, policy, approvals, webhook parsing and audit state.
4. Future control plane: dashboard, scheduler, agents and fleet inventory.

## Flow

```text
GitLab push / merge / pipeline
          ↓
 glabflow event and repository access
          ↓
 OpsForge policy + approval gate
          ↓
 recipe retrieval and checksum/signature checks
          ↓
 Debian Composer dry-run plan
          ↓
 human approval for protected environments
          ↓
 apply, verify, audit and rollback
```

## Security boundaries

- glabflow credentials never pass to the privileged composer process.
- recipes must remain under approved repository paths.
- production requires explicit approval.
- all subprocess arguments are arrays; shell execution is avoided.
- SQLite provides initial durable job/audit state.
