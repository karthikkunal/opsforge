from __future__ import annotations

import json
import sqlite3
import uuid
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from .models import DeploymentRequest, JobState


class JobStore:
    def __init__(self, path: str | Path = "opsforge.db") -> None:
        self.path = str(path)
        self._init()

    @contextmanager
    def connection(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init(self) -> None:
        with self.connection() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS jobs (
                    id TEXT PRIMARY KEY,
                    state TEXT NOT NULL,
                    project_id TEXT NOT NULL,
                    ref TEXT NOT NULL,
                    recipe_path TEXT NOT NULL,
                    environment TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    commit_sha TEXT NOT NULL,
                    variables_json TEXT NOT NULL,
                    output TEXT NOT NULL DEFAULT '',
                    error TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    def create(self, request: DeploymentRequest, state: JobState) -> str:
        job_id = str(uuid.uuid4())
        with self.connection() as conn:
            conn.execute(
                """INSERT INTO jobs
                (id,state,project_id,ref,recipe_path,environment,actor,commit_sha,variables_json)
                VALUES (?,?,?,?,?,?,?,?,?)""",
                (
                    job_id,
                    state.value,
                    request.project_id,
                    request.ref,
                    request.recipe_path,
                    request.environment,
                    request.actor,
                    request.commit_sha,
                    json.dumps(request.variables, sort_keys=True),
                ),
            )
        return job_id

    def update(self, job_id: str, state: JobState, output: str = "", error: str = "") -> None:
        with self.connection() as conn:
            conn.execute(
                """UPDATE jobs SET state=?, output=?, error=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?""",
                (state.value, output, error, job_id),
            )

    def get(self, job_id: str) -> dict[str, object] | None:
        with self.connection() as conn:
            row = conn.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
        return dict(row) if row else None
