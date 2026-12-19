"""Application service boundary for Shiva Core."""

from shiva_ai.core.models import Task
from shiva_ai.core.store import TaskStore


class ShivaCore:
    def __init__(self, store: TaskStore):
        self.store = store

    def submit_goal(self, goal: str) -> Task:
        """Persist a user goal for a future execution worker."""
        return self.store.create(goal)

    def get_task(self, task_id: str) -> Task:
        return self.store.get(task_id)

    def list_tasks(self, limit: int = 50) -> list[Task]:
        return self.store.list(limit)

    def cancel_task(self, task_id: str) -> Task:
        return self.store.cancel(task_id)
