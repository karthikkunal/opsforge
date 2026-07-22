from __future__ import annotations

import asyncio
import os
from pathlib import Path

from .models import ExecutionResult


class ComposerRunner:
    def __init__(self, executable: str = "debian-composer", timeout: int = 1800) -> None:
        self.executable = executable
        self.timeout = timeout

    async def run(
        self,
        recipe: str | Path,
        *,
        dry_run: bool = True,
        variables: dict[str, str] | None = None,
    ) -> ExecutionResult:
        recipe_path = Path(recipe).resolve()
        if not recipe_path.is_file():
            raise FileNotFoundError(recipe_path)

        command = [self.executable]
        if dry_run:
            command.append("--dry-run")
        command.extend(["install", str(recipe_path)])

        env = os.environ.copy()
        for key, value in (variables or {}).items():
            safe_key = "OPSFORGE_VAR_" + key.upper().replace("-", "_")
            env[safe_key] = value

        process = await asyncio.create_subprocess_exec(
            *command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            env=env,
        )
        try:
            stdout, stderr = await asyncio.wait_for(process.communicate(), self.timeout)
        except TimeoutError:
            process.kill()
            await process.wait()
            raise

        return ExecutionResult(
            returncode=process.returncode or 0,
            stdout=stdout.decode(errors="replace"),
            stderr=stderr.decode(errors="replace"),
            command=command,
        )

    @property
    def binary(self) -> str:
        return self.executable

    async def run_command(self, command: list[str]) -> ExecutionResult:
        process = await asyncio.create_subprocess_exec(*command, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        try:
            stdout, stderr = await asyncio.wait_for(process.communicate(), self.timeout)
        except TimeoutError:
            process.kill(); await process.wait(); raise
        return ExecutionResult(process.returncode or 0, stdout.decode(errors="replace"), stderr.decode(errors="replace"), command)
