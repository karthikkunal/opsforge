# OpsForge

**GitLab-driven secure Linux composition, policy enforcement, fleet management, and automated deployment orchestration.**

OpsForge combines GitLab automation with secure Linux system composition. It is designed to help teams define Linux machine configurations as code, review those configurations through GitLab merge requests, verify their security, deploy them to remote Linux agents, monitor configuration drift, and automatically roll back failed deployments.

---

## Table of Contents

* [Overview](#overview)
* [Why OpsForge](#why-opsforge)
* [Core Features](#core-features)
* [Architecture](#architecture)
* [Repository Structure](#repository-structure)
* [System Requirements](#system-requirements)
* [Quick Start](#quick-start)
* [Windows Setup](#windows-setup)
* [Linux and WSL Setup](#linux-and-wsl-setup)
* [Docker Setup](#docker-setup)
* [Environment Configuration](#environment-configuration)
* [Running the Control Plane](#running-the-control-plane)
* [Running a Linux Agent](#running-a-linux-agent)
* [Recipe Workflow](#recipe-workflow)
* [Recipe Signing](#recipe-signing)
* [GitLab Approval Workflow](#gitlab-approval-workflow)
* [Policy Evaluation](#policy-evaluation)
* [SBOM and Vulnerability Scanning](#sbom-and-vulnerability-scanning)
* [Fleet Management](#fleet-management)
* [Configuration Drift Detection](#configuration-drift-detection)
* [Deployment Strategies](#deployment-strategies)
* [Automatic Rollback](#automatic-rollback)
* [AI-Assisted Recipe Generation](#ai-assisted-recipe-generation)
* [Authentication and Authorization](#authentication-and-authorization)
* [API and Dashboard](#api-and-dashboard)
* [Testing](#testing)
* [Production Deployment](#production-deployment)
* [Security Considerations](#security-considerations)
* [Troubleshooting](#troubleshooting)
* [Development Workflow](#development-workflow)
* [Roadmap](#roadmap)
* [License](#license)

---

## Overview

OpsForge is a secure automation platform for composing, validating, approving, deploying, and maintaining Linux systems.

It integrates two major capabilities:

1. **GitLab workflow automation**

   * Merge-request approvals
   * Commit verification
   * Deployment status reporting
   * Webhook-driven orchestration
   * GitLab project and environment integration

2. **Linux system composition**

   * Declarative installation recipes
   * Package and configuration management
   * Remote machine execution
   * Hardware-aware configuration
   * Verification and rollback

OpsForge acts as the control plane between GitLab repositories and managed Linux machines.

A typical workflow looks like this:

```text
Engineer creates or updates a recipe
              ↓
GitLab merge request is opened
              ↓
OpsForge validates syntax and signatures
              ↓
OPA evaluates security policies
              ↓
Syft generates an SBOM
              ↓
Trivy or Grype scans for vulnerabilities
              ↓
Required human approvals are collected
              ↓
Deployment job is queued
              ↓
Remote Linux agents receive the job
              ↓
Canary or rolling deployment begins
              ↓
Post-deployment verification runs
              ↓
Deployment is committed or rolled back
              ↓
GitLab environment status is updated
```

---

## Why OpsForge

Traditional configuration-management tools can install software, but organizations often require additional controls:

* Signed configuration artifacts
* Human review before production deployment
* Policy-as-code validation
* Supply-chain security checks
* Machine identity and mutual TLS
* Deployment history and audit evidence
* Controlled canary or rolling release strategies
* Automatic rollback after failed verification
* Configuration drift detection
* Git-based operational workflows

OpsForge brings these controls together in one platform.

---

## Core Features

### Secure recipes

* Declarative Linux system recipes
* Ed25519 digital signatures
* Trusted public-key management
* Key fingerprints
* Key revocation
* Recipe checksum verification
* Remote recipe registry support
* Human-readable and machine-readable validation output

### GitLab integration

* Merge-request approval enforcement
* Required approval count
* Approved-user or approved-group requirements
* Exact commit SHA verification
* GitLab webhook processing
* Deployment and environment status updates
* Pipeline-compatible API and CLI operations

### Remote Linux agents

* Mutual TLS communication
* Agent identity validation
* Machine registration
* Heartbeat tracking
* Command execution restrictions
* Deployment job retrieval
* Result and log reporting
* Per-agent labels and capabilities

### Fleet management

* Machine inventory
* Machine groups
* Environment classification
* Label-based targeting
* Operating-system and architecture metadata
* Online and offline status
* Deployment eligibility checks

### Policy as code

* OPA integration
* Rego-based deployment rules
* Protected-environment policies
* Signed-recipe requirements
* Vulnerability threshold enforcement
* Approval requirements
* Environment-specific policy decisions

### Software supply-chain security

* CycloneDX SBOM generation using Syft
* Vulnerability scanning with Trivy
* Vulnerability scanning with Grype
* Severity thresholds
* Scan-result storage
* Deployment blocking for unacceptable findings

### Deployment orchestration

* Dry-run planning
* Canary deployment
* Rolling deployment
* Configurable batch size
* Maximum unavailable machines
* Pause between batches
* Verification after each stage
* Automatic rollback
* Deployment history

### Distributed processing

* Redis-backed queues
* NATS-backed queues
* In-memory development queue
* Durable job records
* Retry handling
* Job status tracking
* Worker separation

### Authentication and authorization

* OpenID Connect authentication
* JWT validation
* Role-based access control
* Viewer, operator, approver and administrator roles
* Protected API operations
* Human identity attached to approvals

### AI-assisted recipes

* Local Ollama integration
* Natural-language recipe generation
* Recipe explanation
* Validation and risk review
* Mandatory human approval
* AI output cannot deploy directly

### Dashboard and APIs

* FastAPI control plane
* OpenAPI documentation
* WebSocket live logs
* Deployment status API
* Fleet inventory API
* Approval API
* Scan result API
* Starter browser dashboard

---

## Architecture

```text
┌─────────────────────────────────────────────────────┐
│                    GitLab                           │
│                                                     │
│  Repositories ─ Merge Requests ─ Pipelines          │
│  Webhooks ─ Environments ─ Deployment Status        │
└───────────────────────┬─────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│              OpsForge Control Plane                 │
│                                                     │
│  FastAPI API                                        │
│  GitLab Adapter                                     │
│  Approval Engine                                    │
│  Recipe Verification                               │
│  OPA Policy Client                                  │
│  SBOM and Vulnerability Scanner                     │
│  Deployment Orchestrator                            │
│  Fleet Inventory                                   │
│  Drift Detector                                    │
│  Rollback Manager                                  │
│  OIDC and RBAC                                     │
│  AI Recipe Assistant                               │
└──────────────┬───────────────────────┬──────────────┘
               │                       │
               ▼                       ▼
┌──────────────────────┐   ┌──────────────────────────┐
│ Redis or NATS Queue  │   │ PostgreSQL or SQLite     │
│                      │   │                          │
│ Deployment jobs      │   │ Jobs                     │
│ Agent messages       │   │ Machines                 │
│ Events               │   │ Approvals                │
└───────────┬──────────┘   │ Deployments              │
            │              │ Audit records            │
            ▼              └──────────────────────────┘
┌─────────────────────────────────────────────────────┐
│                 Remote Linux Agents                 │
│                                                     │
│  mTLS Agent                                         │
│  Debian Composer                                    │
│  Syft                                               │
│  Trivy or Grype                                     │
│  Verification checks                               │
│  Snapshot and rollback                             │
└─────────────────────────────────────────────────────┘
```

---

## Repository Structure

```text
opsforge/
├── opsforge_bridge/
│   ├── agent.py
│   ├── ai.py
│   ├── api.py
│   ├── approvals.py
│   ├── auth.py
│   ├── cli.py
│   ├── composer.py
│   ├── deployments.py
│   ├── drift.py
│   ├── fleet.py
│   ├── gitlab_adapter.py
│   ├── models.py
│   ├── opa.py
│   ├── orchestrator.py
│   ├── policy.py
│   ├── queueing.py
│   ├── rollback.py
│   ├── security.py
│   ├── signing.py
│   ├── store.py
│   ├── strategies.py
│   ├── supply_chain.py
│   └── webhook.py
├── services/
│   ├── glabflow/
│   └── debian-composer/
├── config/
├── certificates/
├── policies/
│   └── deploy.rego
├── recipes/
├── tests/
├── web/
│   └── index.html
├── scripts/
├── docs/
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env.example
└── README.md
```

---

## System Requirements

### Control plane

Minimum:

* Python 3.11 or later
* Git
* Docker Desktop or Docker Engine
* 4 GB RAM
* 2 CPU cores
* 5 GB free storage

Recommended:

* Python 3.12
* Docker Compose v2
* 8 GB RAM
* 4 CPU cores
* PostgreSQL
* Redis or NATS

### Managed Linux agents

Supported targets should be Debian-derived Linux systems:

* Debian 12 or later
* Ubuntu 22.04 or later
* Ubuntu Server
* Kali Linux where compatible
* Linux Mint where compatible

Agent requirements:

* Python 3.11 or later
* Debian Composer
* systemd
* OpenSSL
* curl
* Git
* Optional Syft
* Optional Trivy
* Optional Grype
* Snapshot provider such as Snapper where rollback is required

### Windows users

Windows can run the OpsForge control plane.

Linux system modifications must run in one of these environments:

* WSL2
* Linux virtual machine
* Remote Debian or Ubuntu machine
* Docker-based test system
* Dedicated Linux agent

---

## Quick Start

Clone the repository:

```bash
git clone https://github.com/karthikkunal/opsforge.git
cd opsforge
```

Create a Python environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install OpsForge:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev,queues]"
```

Copy the environment template:

```bash
cp .env.example .env
```

Run tests:

```bash
pytest -q
```

Start the platform:

```bash
docker compose up --build
```

Open:

```text
API:       http://localhost:8080
API Docs:  http://localhost:8080/docs
Dashboard: http://localhost:8080/dashboard
OPA:       http://localhost:8181
```

---

## Windows Setup

### 1. Clone the repository

Open PowerShell:

```powershell
cd $HOME
git clone https://github.com/karthikkunal/opsforge.git
cd opsforge
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -e ".[dev,queues]"
```

### 4. Create local configuration

```powershell
Copy-Item .env.example .env
```

Edit it:

```powershell
notepad .env
```

### 5. Run tests

```powershell
pytest -q
```

### 6. Start Docker services

Ensure Docker Desktop is running:

```powershell
docker version
docker compose version
```

Start OpsForge:

```powershell
docker compose up --build
```

### 7. Open the application

```text
http://localhost:8080
http://localhost:8080/docs
```

---

## Linux and WSL Setup

Install base packages:

```bash
sudo apt update
sudo apt install -y \
  python3 \
  python3-venv \
  python3-pip \
  git \
  curl \
  openssl \
  docker.io \
  docker-compose-plugin
```

Allow the current user to run Docker:

```bash
sudo usermod -aG docker "$USER"
```

Log out and sign in again.

Clone and install:

```bash
git clone https://github.com/karthikkunal/opsforge.git
cd opsforge

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -e ".[dev,queues]"
```

Start the stack:

```bash
cp .env.example .env
docker compose up --build
```

---

## Docker Setup

The Docker Compose stack should contain these services:

```text
opsforge-api
opsforge-worker
redis
nats
opa
postgres
ollama
```

Some services may be optional through Compose profiles.

Start the default services:

```bash
docker compose up --build
```

Run in detached mode:

```bash
docker compose up --build -d
```

Check status:

```bash
docker compose ps
```

Follow logs:

```bash
docker compose logs -f
```

Stop services:

```bash
docker compose down
```

Delete development volumes:

```bash
docker compose down -v
```

Do not delete production volumes unless backups exist.

---

## Environment Configuration

Create `.env` from `.env.example`.

Recommended variables:

```dotenv
OPSFORGE_ENV=development
OPSFORGE_HOST=0.0.0.0
OPSFORGE_PORT=8080

OPSFORGE_DATABASE_URL=sqlite:///./opsforge.db

OPSFORGE_QUEUE_BACKEND=memory
OPSFORGE_REDIS_URL=redis://redis:6379/0
OPSFORGE_NATS_URL=nats://nats:4222

OPSFORGE_OPA_URL=http://opa:8181
OPSFORGE_OPA_POLICY_PATH=/v1/data/opsforge/deploy/allow

OPSFORGE_GITLAB_URL=https://gitlab.com
OPSFORGE_GITLAB_TOKEN=
OPSFORGE_GITLAB_WEBHOOK_SECRET=

OPSFORGE_OIDC_ISSUER=
OPSFORGE_OIDC_AUDIENCE=
OPSFORGE_OIDC_JWKS_URL=

OPSFORGE_CA_CERT=certificates/ca.crt
OPSFORGE_SERVER_CERT=certificates/server.crt
OPSFORGE_SERVER_KEY=certificates/server.key

OPSFORGE_TRUSTED_KEYS=trusted-keys
OPSFORGE_RECIPES_DIR=recipes
OPSFORGE_ARTIFACTS_DIR=artifacts

OPSFORGE_SYFT_BINARY=syft
OPSFORGE_TRIVY_BINARY=trivy
OPSFORGE_GRYPE_BINARY=grype
OPSFORGE_COMPOSER_BINARY=debian-composer

OPSFORGE_AI_PROVIDER=ollama
OPSFORGE_OLLAMA_URL=http://ollama:11434
OPSFORGE_OLLAMA_MODEL=qwen2.5-coder:7b
OPSFORGE_AI_REQUIRE_HUMAN_APPROVAL=true
```

Never commit `.env`, private keys, tokens, passwords or generated certificates.

---

## Running the Control Plane

Run directly with Python:

```bash
uvicorn opsforge_bridge.api:app \
  --host 0.0.0.0 \
  --port 8080 \
  --reload
```

Run the worker separately:

```bash
opsforge worker
```

Run environment checks:

```bash
opsforge doctor
```

Check API health:

```bash
curl http://localhost:8080/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

---

## Running a Linux Agent

Each managed Linux machine runs an OpsForge agent.

### 1. Install the agent

```bash
git clone https://github.com/karthikkunal/opsforge.git
cd opsforge

python3 -m venv .venv
source .venv/bin/activate

pip install -e .
```

### 2. Install Debian Composer

Place the Debian Composer binary in the machine path:

```bash
sudo install -m 0755 debian-composer /usr/local/bin/debian-composer
```

Verify:

```bash
debian-composer --version
```

### 3. Configure certificates

Copy these files securely:

```text
/etc/opsforge/ca.crt
/etc/opsforge/agent.crt
/etc/opsforge/agent.key
```

Protect the private key:

```bash
sudo chmod 600 /etc/opsforge/agent.key
sudo chown root:root /etc/opsforge/agent.key
```

### 4. Configure the agent

Example:

```dotenv
OPSFORGE_CONTROL_PLANE=https://opsforge.example.com
OPSFORGE_AGENT_ID=server-001
OPSFORGE_AGENT_GROUP=production-web
OPSFORGE_AGENT_CERT=/etc/opsforge/agent.crt
OPSFORGE_AGENT_KEY=/etc/opsforge/agent.key
OPSFORGE_CA_CERT=/etc/opsforge/ca.crt
```

### 5. Start the agent

```bash
opsforge agent run
```

For production, create a systemd service.

Example:

```ini
[Unit]
Description=OpsForge Agent
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=root
Group=root
EnvironmentFile=/etc/opsforge/agent.env
ExecStart=/opt/opsforge/.venv/bin/opsforge agent run
Restart=always
RestartSec=10
NoNewPrivileges=true
PrivateTmp=true
ProtectHome=true

[Install]
WantedBy=multi-user.target
```

Install it:

```bash
sudo cp deploy/systemd/opsforge-agent.service \
  /etc/systemd/system/opsforge-agent.service

sudo systemctl daemon-reload
sudo systemctl enable --now opsforge-agent
```

Check status:

```bash
sudo systemctl status opsforge-agent
```

---

## Recipe Workflow

A recipe describes the desired Linux system state.

Example:

```yaml
apiVersion: opsforge.io/v1
kind: SystemRecipe

metadata:
  name: secure-mlops-workstation
  version: 1.0.0

targets:
  distributions:
    - debian
    - ubuntu
  architectures:
    - amd64
    - arm64

packages:
  apt:
    - git
    - curl
    - docker.io
    - python3
    - python3-venv

services:
  enabled:
    - docker

security:
  firewall:
    enabled: true
  ssh:
    permitRootLogin: false
    passwordAuthentication: false

verification:
  commands:
    - git --version
    - docker --version
    - python3 --version

rollback:
  enabled: true
  provider: auto
```

Validate:

```bash
opsforge recipe validate recipes/secure-mlops-workstation.yaml
```

Generate a deployment plan:

```bash
opsforge recipe plan recipes/secure-mlops-workstation.yaml
```

Run a dry run:

```bash
opsforge deploy create \
  --recipe recipes/secure-mlops-workstation.yaml \
  --group staging \
  --dry-run
```

---

## Recipe Signing

Generate an Ed25519 signing key:

```bash
opsforge key generate \
  --name karthik \
  --output private-keys/karthik.key
```

Export the public key:

```bash
opsforge key export \
  --private-key private-keys/karthik.key \
  --output trusted-keys/karthik.pub
```

Sign a recipe:

```bash
opsforge recipe sign \
  recipes/secure-mlops-workstation.yaml \
  --key private-keys/karthik.key
```

Verify it:

```bash
opsforge recipe verify \
  recipes/secure-mlops-workstation.yaml
```

List trusted keys:

```bash
opsforge key list
```

Revoke a key:

```bash
opsforge key revoke <fingerprint>
```

Private signing keys must never be stored in the repository.

---

## GitLab Approval Workflow

OpsForge can require a GitLab merge request to be approved before deployment.

The deployment request should include:

```json
{
  "project_id": 123456,
  "merge_request_iid": 42,
  "commit_sha": "a1b2c3d4...",
  "environment": "production",
  "recipe_path": "recipes/production.yaml"
}
```

OpsForge verifies:

* The merge request exists
* The merge request is open or merged according to policy
* The requested commit matches the merge-request commit
* Required approvals are present
* The recipe path belongs to the approved commit
* Protected-environment rules are satisfied

Configure GitLab:

```dotenv
OPSFORGE_GITLAB_URL=https://gitlab.com
OPSFORGE_GITLAB_TOKEN=glpat-redacted
OPSFORGE_GITLAB_WEBHOOK_SECRET=replace-with-long-random-value
```

Create a GitLab webhook pointing to:

```text
https://your-opsforge-domain.example.com/webhooks/gitlab
```

Subscribe to:

* Merge request events
* Pipeline events
* Deployment events
* Push events where required

Use the same webhook secret in GitLab and OpsForge.

---

## Policy Evaluation

OpsForge uses Open Policy Agent.

Default policy location:

```text
policies/deploy.rego
```

Example policy:

```rego
package opsforge.deploy

default allow := false

allow if {
    input.recipe.signature_valid == true
    input.approvals.approved == true
    input.scan.critical == 0
    input.deployment.environment != "production"
}

allow if {
    input.recipe.signature_valid == true
    input.approvals.approved == true
    input.approvals.count >= 2
    input.scan.critical == 0
    input.scan.high <= 3
    input.deployment.environment == "production"
}
```

Test policy:

```bash
opa test policies
```

Evaluate manually:

```bash
opa eval \
  --data policies/deploy.rego \
  --input examples/policy-input.json \
  "data.opsforge.deploy.allow"
```

---

## SBOM and Vulnerability Scanning

### Install Syft

Verify:

```bash
syft version
```

Generate an SBOM:

```bash
syft dir:. -o cyclonedx-json > artifacts/sbom.json
```

### Install Trivy

Verify:

```bash
trivy version
```

Scan the project:

```bash
trivy fs \
  --format json \
  --output artifacts/trivy.json \
  .
```

### Install Grype

Verify:

```bash
grype version
```

Scan the SBOM:

```bash
grype sbom:artifacts/sbom.json \
  -o json \
  > artifacts/grype.json
```

Using OpsForge:

```bash
opsforge scan sbom .
opsforge scan vulnerabilities artifacts/sbom.json
```

Production policy should block deployment when critical vulnerabilities exceed the configured threshold.

---

## Fleet Management

Register a machine:

```bash
opsforge fleet register \
  --agent-id server-001 \
  --hostname web-01 \
  --group production-web \
  --label region=india \
  --label role=web
```

List machines:

```bash
opsforge fleet list
```

List a group:

```bash
opsforge fleet list --group production-web
```

Show one machine:

```bash
opsforge fleet inspect server-001
```

Mark a machine as unavailable:

```bash
opsforge fleet disable server-001
```

Example inventory:

```yaml
groups:
  production-web:
    strategy: rolling
    batchSize: 2
    maxUnavailable: 1

machines:
  - id: server-001
    hostname: web-01
    labels:
      region: india
      role: web

  - id: server-002
    hostname: web-02
    labels:
      region: india
      role: web
```

---

## Configuration Drift Detection

OpsForge compares the expected recipe state with the current machine state.

Drift examples:

```text
Expected package: docker.io installed
Actual package:   not installed

Expected SSH root login: disabled
Actual SSH root login:   enabled

Expected service: wazuh-agent active
Actual service:   inactive
```

Run drift detection:

```bash
opsforge drift check --group production-web
```

Display only critical drift:

```bash
opsforge drift check \
  --group production-web \
  --severity critical
```

Create a remediation plan:

```bash
opsforge drift remediate \
  --group production-web \
  --dry-run
```

Automatic remediation should only be enabled for explicitly approved low-risk changes.

---

## Deployment Strategies

### Immediate

Deploy to every target:

```bash
opsforge deploy create \
  --recipe recipes/base.yaml \
  --group development \
  --strategy immediate
```

### Canary

Deploy to a small subset first:

```bash
opsforge deploy create \
  --recipe recipes/production.yaml \
  --group production-web \
  --strategy canary \
  --canary-count 1
```

The remaining machines proceed only after canary verification succeeds.

### Rolling

Deploy in controlled batches:

```bash
opsforge deploy create \
  --recipe recipes/production.yaml \
  --group production-web \
  --strategy rolling \
  --batch-size 2 \
  --max-unavailable 1
```

### Approval-only planning

Generate the plan without execution:

```bash
opsforge deploy create \
  --recipe recipes/production.yaml \
  --group production-web \
  --dry-run
```

---

## Automatic Rollback

Before deployment, OpsForge requests a snapshot when supported.

The process is:

```text
Create snapshot
      ↓
Apply recipe
      ↓
Run verification
      ↓
Verification passed?
  ├── Yes → Commit deployment
  └── No  → Restore snapshot
```

Verification example:

```yaml
verification:
  commands:
    - systemctl is-active docker
    - docker info
    - test -f /etc/opsforge/managed
  timeoutSeconds: 120
```

Enable rollback:

```yaml
rollback:
  enabled: true
  automatic: true
  provider: snapper
```

View rollback history:

```bash
opsforge deployment history
```

Manually roll back:

```bash
opsforge deployment rollback <deployment-id>
```

---

## AI-Assisted Recipe Generation

OpsForge can generate a draft recipe using a local Ollama model.

Start Ollama:

```bash
ollama serve
```

Pull a model:

```bash
ollama pull qwen2.5-coder:7b
```

Configure:

```dotenv
OPSFORGE_AI_PROVIDER=ollama
OPSFORGE_OLLAMA_URL=http://localhost:11434
OPSFORGE_OLLAMA_MODEL=qwen2.5-coder:7b
OPSFORGE_AI_REQUIRE_HUMAN_APPROVAL=true
```

Generate a proposal:

```bash
opsforge ai generate \
  "Create a hardened MLOps workstation with Docker, Kubernetes, Terraform, MLflow, Wazuh and Zeek."
```

The generated recipe remains a proposal.

It must pass:

1. Schema validation
2. Signature validation
3. Security-policy evaluation
4. SBOM generation
5. Vulnerability scanning
6. Named human approval

AI-generated output must never execute directly as root.

---

## Authentication and Authorization

OpsForge supports OIDC-compatible identity providers.

Example providers:

* Keycloak
* Auth0
* Okta
* Microsoft Entra ID
* GitLab OIDC
* Google Workspace through an OIDC broker

Configure:

```dotenv
OPSFORGE_OIDC_ISSUER=https://identity.example.com/realms/opsforge
OPSFORGE_OIDC_AUDIENCE=opsforge-api
OPSFORGE_OIDC_JWKS_URL=https://identity.example.com/realms/opsforge/protocol/openid-connect/certs
```

Suggested roles:

| Role              | Permissions                                           |
| ----------------- | ----------------------------------------------------- |
| Viewer            | Read deployments, fleets and scan results             |
| Operator          | Create non-production deployments                     |
| Approver          | Approve protected deployments                         |
| Security reviewer | Review policies and scan findings                     |
| Administrator     | Manage agents, keys, roles and production deployments |

Production deployment should require explicit approval from an authorized approver.

---

## API and Dashboard

Start the API:

```bash
uvicorn opsforge_bridge.api:app \
  --host 0.0.0.0 \
  --port 8080
```

Open Swagger UI:

```text
http://localhost:8080/docs
```

Typical API paths:

```text
GET  /health
GET  /api/v1/fleet
GET  /api/v1/fleet/{agent_id}
POST /api/v1/fleet/register

GET  /api/v1/deployments
POST /api/v1/deployments
GET  /api/v1/deployments/{deployment_id}
POST /api/v1/deployments/{deployment_id}/approve
POST /api/v1/deployments/{deployment_id}/rollback

POST /api/v1/recipes/validate
POST /api/v1/recipes/verify
POST /api/v1/scans
POST /api/v1/drift/check

GET  /api/v1/logs/{deployment_id}
WS   /ws/deployments/{deployment_id}/logs
```

The dashboard should display:

* Registered machines
* Online and offline agents
* Current deployments
* Canary and rolling progress
* Approval status
* Recipe signature status
* Vulnerability findings
* Drift findings
* Rollback history
* Live deployment logs

---

## Testing

Run all tests:

```bash
pytest -q
```

Verbose mode:

```bash
pytest -v
```

Coverage:

```bash
pytest \
  --cov=opsforge_bridge \
  --cov-report=term-missing \
  --cov-report=html
```

Run formatting:

```bash
ruff format .
```

Run linting:

```bash
ruff check .
```

Run type checks:

```bash
mypy opsforge_bridge
```

Run the complete local quality gate:

```bash
ruff format --check .
ruff check .
mypy opsforge_bridge
pytest -q
```

Test OPA policies:

```bash
opa test policies
```

Validate Docker Compose:

```bash
docker compose config
```

---

## Production Deployment

For production, replace development defaults:

* SQLite → PostgreSQL
* In-memory queue → Redis or NATS
* Self-signed certificates → organization-managed PKI
* Local files → encrypted durable artifact storage
* Development OIDC → production identity provider
* Local Ollama → controlled internal AI service
* Single API instance → multiple API replicas
* Local logs → centralized log platform
* HTTP → HTTPS
* Root container → non-root container
* Default secrets → external secret manager

Recommended production components:

```text
Reverse proxy or ingress
TLS certificates
OpsForge API replicas
Worker replicas
PostgreSQL
Redis or NATS
OPA
Artifact storage
Centralized logging
Metrics and alerting
OIDC provider
Remote Linux agents
```

Production checklist:

* Rotate all secrets
* Use signed images
* Pin container versions
* Back up PostgreSQL
* Back up signing-key metadata
* Protect trusted-key configuration
* Restrict network access
* Enable audit logging
* Configure alerting
* Test rollback
* Test agent certificate revocation
* Test disaster recovery
* Require production approvals

---

## Security Considerations

* Never commit private keys
* Never log access tokens
* Store GitLab tokens in a secret manager
* Require HTTPS
* Require mTLS for agents
* Reject expired or revoked certificates
* Reject unsigned production recipes
* Reject unapproved commit SHAs
* Use least-privilege agent permissions
* Restrict agent command execution
* Sandbox recipe hooks
* Disable agent network access when unnecessary
* Verify downloaded checksums
* Scan all artifacts
* Keep audit records
* Avoid arbitrary shell execution
* Require human approval for AI-generated recipes
* Review every production policy change

---

## Troubleshooting

### `python` is not recognized

Install Python and verify:

```powershell
python --version
```

On Linux:

```bash
python3 --version
```

### Virtual environment activation is blocked

PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\.venv\Scripts\Activate.ps1
```

### Docker daemon is not running

Start Docker Desktop, then:

```powershell
docker version
```

On Linux:

```bash
sudo systemctl enable --now docker
```

### Port 8080 is already in use

PowerShell:

```powershell
Get-NetTCPConnection -LocalPort 8080
```

Run OpsForge on another port:

```powershell
uvicorn opsforge_bridge.api:app --port 8081
```

### Redis connection fails

Check:

```bash
docker compose ps redis
docker compose logs redis
```

Confirm:

```dotenv
OPSFORGE_REDIS_URL=redis://redis:6379/0
```

### NATS connection fails

Check:

```bash
docker compose ps nats
docker compose logs nats
```

### OPA denies every deployment

Inspect policy input:

```bash
opsforge policy evaluate \
  --input examples/policy-input.json
```

Test policies:

```bash
opa test policies
```

### Syft, Trivy or Grype is missing

Check:

```bash
syft version
trivy version
grype version
```

Install the missing tool on the worker or agent machine.

### Debian Composer cannot run on Windows

Run it inside:

* WSL2
* Debian or Ubuntu virtual machine
* Remote Linux agent
* Linux container where supported

### Agent certificate failure

Check:

* Certificate common name
* Certificate expiration
* Trusted CA
* Server name
* File permissions
* System clock

Test:

```bash
openssl verify \
  -CAfile /etc/opsforge/ca.crt \
  /etc/opsforge/agent.crt
```

---

## Development Workflow

Create a feature branch:

```bash
git checkout -b feat/feature-name
```

Install development dependencies:

```bash
pip install -e ".[dev,queues]"
```

Run checks:

```bash
ruff format .
ruff check .
mypy opsforge_bridge
pytest -q
```

Commit:

```bash
git add .
git commit -m "feat: describe the feature"
```

Push:

```bash
git push -u origin feat/feature-name
```

Open a pull request against `main`.

Recommended commit conventions:

```text
feat: new feature
fix: bug fix
docs: documentation
test: tests
refactor: internal change
security: security improvement
ci: continuous integration
chore: maintenance
```

---

## Roadmap

### Phase 1

* Stable control-plane API
* Durable database migrations
* Remote registry integration
* Recipe signing
* GitLab approval enforcement
* Basic Linux agent
* Fleet inventory
* OPA policy checks

### Phase 2

* Canary and rolling deployments
* Drift detection
* Automatic rollback
* Syft SBOM generation
* Trivy and Grype scanning
* Redis and NATS workers
* Live logs

### Phase 3

* Production OIDC
* Complete RBAC
* Certificate lifecycle management
* Agent auto-enrollment
* Advanced dashboard
* Audit-log export
* Notification integrations

### Phase 4

* Kubernetes deployment
* Multi-tenant organizations
* Policy bundles
* GitOps reconciliation
* Scheduled compliance scans
* AI-assisted remediation
* Signed OCI recipe bundles
* Multi-cloud Linux fleet management

---

## License

OpsForge is a combined platform containing independently licensed components.

Before distributing binaries or modified upstream source, review the licenses of:

* OpsForge original integration code
* Glabflow
* Debian Composer
* All bundled third-party dependencies

Preserve upstream copyright notices and license files.

---

## Project Status

OpsForge is currently an early-stage advanced automation platform.

Use it first in:

* Local development
* Test labs
* Disposable Linux virtual machines
* Non-production environments

Do not use it for critical production systems until security reviews, integration tests, backups, agent identity controls, rollback tests and operational runbooks are complete.

---

## Maintainer

**Karthik**

GitHub: `@karthikkunal`

Project: `karthikkunal/opsforge`
