from __future__ import annotations

import argparse
import asyncio
import json
import shutil
import sys
from pathlib import Path

from .composer import ComposerRunner
from .models import DeploymentRequest
from .orchestrator import Orchestrator
from .store import JobStore


def doctor() -> int:
    checks = {
        "python": sys.version.split()[0],
        "git": shutil.which("git"),
        "debian-composer": shutil.which("debian-composer"),
    }
    print(json.dumps(checks, indent=2))
    return 0 if checks["git"] else 1


async def submit(args: argparse.Namespace) -> int:
    request = DeploymentRequest(
        project_id=args.project,
        ref=args.ref,
        recipe_path=args.recipe,
        environment=args.environment,
        actor=args.actor,
    )
    store = JobStore(args.database)
    orchestrator = Orchestrator(store, ComposerRunner(args.composer))
    job_id = await orchestrator.submit(request, Path(args.checkout))
    print(job_id)
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(prog="opsforge")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor")

    submit_parser = sub.add_parser("submit")
    submit_parser.add_argument("--project", required=True)
    submit_parser.add_argument("--ref", default="main")
    submit_parser.add_argument("--recipe", required=True)
    submit_parser.add_argument("--environment", default="development")
    submit_parser.add_argument("--actor", default="local-user")
    submit_parser.add_argument("--checkout", default=".")
    submit_parser.add_argument("--database", default="opsforge.db")
    submit_parser.add_argument("--composer", default="debian-composer")

    args = parser.parse_args()
    if args.command == "doctor":
        raise SystemExit(doctor())
    if args.command == "submit":
        raise SystemExit(asyncio.run(submit(args)))


if __name__ == "__main__":
    main()
