from shiva_ai.core.engine import ShivaCore
from shiva_ai.core.models import TaskStatus
from shiva_ai.core.store import TaskNotFoundError, TaskStore


def test_submit_and_get_task(tmp_path):
    core = ShivaCore(TaskStore(tmp_path / "test.sqlite3"))

    task = core.submit_goal("Build the first Shiva Core milestone")

    assert task.goal == "Build the first Shiva Core milestone"
    assert task.status is TaskStatus.QUEUED
    assert core.get_task(task.id).id == task.id


def test_list_tasks_returns_newest_first_and_respects_limit(tmp_path):
    core = ShivaCore(TaskStore(tmp_path / "test.sqlite3"))
    first = core.submit_goal("first")
    second = core.submit_goal("second")

    tasks = core.list_tasks(limit=1)

    assert len(tasks) == 1
    assert tasks[0].id == second.id
    assert tasks[0].id != first.id


def test_cancel_queued_task(tmp_path):
    core = ShivaCore(TaskStore(tmp_path / "test.sqlite3"))
    task = core.submit_goal("cancel me")

    cancelled = core.cancel_task(task.id)

    assert cancelled.status is TaskStatus.CANCELLED
    assert core.cancel_task(task.id).status is TaskStatus.CANCELLED


def test_missing_task_raises(tmp_path):
    store = TaskStore(tmp_path / "test.sqlite3")

    try:
        store.get("missing")
    except TaskNotFoundError:
        pass
    else:
        raise AssertionError("Expected TaskNotFoundError")


def test_empty_goal_is_rejected(tmp_path):
    store = TaskStore(tmp_path / "test.sqlite3")

    try:
        store.create("   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")
