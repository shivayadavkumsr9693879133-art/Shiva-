"""SQLite persistence for tasks with explicitly closed connections."""

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from typing import Iterator
from uuid import uuid4

from shiva_ai.core.models import Task, TaskStatus


class TaskNotFoundError(Exception):
    """Raised when a task identifier does not exist."""


class TaskConflictError(Exception):
    """Raised when a task cannot transition to the requested state."""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class TaskStore:
    def __init__(self, database_path: Path):
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        return connection

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        connection = self._connect()
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def initialize(self) -> None:
        with self._connection() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id TEXT PRIMARY KEY,
                    goal TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )

    @staticmethod
    def _to_task(row: sqlite3.Row) -> Task:
        return Task(
            id=row["id"],
            goal=row["goal"],
            status=TaskStatus(row["status"]),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def create(self, goal: str) -> Task:
        normalized = goal.strip()
        if not normalized:
            raise ValueError("Task goal cannot be empty.")
        task_id = str(uuid4())
        now = _now()
        with self._connection() as connection:
            connection.execute(
                "INSERT INTO tasks (id, goal, status, created_at, updated_at) VALUES (?, ?, ?, ?, ?)",
                (task_id, normalized, TaskStatus.QUEUED.value, now, now),
            )
            row = connection.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
        return self._to_task(row)

    def get(self, task_id: str) -> Task:
        with self._connection() as connection:
            row = connection.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
        if row is None:
            raise TaskNotFoundError(task_id)
        return self._to_task(row)

    def list(self, limit: int = 50) -> list[Task]:
        safe_limit = max(1, min(limit, 100))
        with self._connection() as connection:
            rows = connection.execute(
                "SELECT * FROM tasks ORDER BY created_at DESC LIMIT ?",
                (safe_limit,),
            ).fetchall()
        return [self._to_task(row) for row in rows]

    def cancel(self, task_id: str) -> Task:
        task = self.get(task_id)
        if task.status == TaskStatus.CANCELLED:
            return task
        if task.status != TaskStatus.QUEUED:
            raise TaskConflictError(
                f"Cannot cancel a task in state '{task.status.value}'."
            )
        now = _now()
        with self._connection() as connection:
            connection.execute(
                "UPDATE tasks SET status = ?, updated_at = ? WHERE id = ? AND status = ?",
                (
                    TaskStatus.CANCELLED.value,
                    now,
                    task_id,
                    TaskStatus.QUEUED.value,
                ),
            )
        return self.get(task_id)
