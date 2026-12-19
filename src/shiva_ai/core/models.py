"""Domain models for the first Shiva Core task lifecycle."""

from dataclasses import dataclass
from enum import Enum


class TaskStatus(str, Enum):
    QUEUED = "queued"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class Task:
    id: str
    goal: str
    status: TaskStatus
    created_at: str
    updated_at: str
