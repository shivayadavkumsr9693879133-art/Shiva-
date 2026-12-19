"""HTTP routes for the first working Shiva AI backend slice."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from shiva_ai.core.engine import ShivaCore
from shiva_ai.core.models import Task, TaskStatus
from shiva_ai.core.store import TaskConflictError, TaskNotFoundError


class TaskCreateRequest(BaseModel):
    goal: str = Field(min_length=1, max_length=4000)


class TaskResponse(BaseModel):
    id: str
    goal: str
    status: TaskStatus
    created_at: str
    updated_at: str

    @classmethod
    def from_task(cls, task: Task) -> "TaskResponse":
        return cls(
            id=task.id,
            goal=task.goal,
            status=task.status,
            created_at=task.created_at,
            updated_at=task.updated_at,
        )


def build_router(core: ShivaCore) -> APIRouter:
    router = APIRouter(prefix="/api/v1")

    @router.get("/capabilities")
    def capabilities() -> dict:
        return {
            "product": "Shiva AI",
            "ecosystem": "Infinity World",
            "capabilities": [
                {"id": "health_check", "status": "tested-in-code", "note": "HTTP health endpoint"},
                {"id": "task_intake", "status": "implemented", "note": "Goals are persisted as queued tasks"},
                {"id": "task_execution", "status": "planned", "note": "Execution worker is not implemented yet"},
                {"id": "model_provider", "status": "planned", "note": "No external model is connected in this milestone"},
                {"id": "memory", "status": "planned", "note": "Persistent project/user memory is not implemented yet"},
                {"id": "browser_computer_control", "status": "planned", "note": "No desktop control is active in this service"},
                {"id": "voice", "status": "planned", "note": "Voice input/output is not implemented yet"},
            ],
        }

    @router.post("/tasks", response_model=TaskResponse, status_code=201)
    def create_task(payload: TaskCreateRequest) -> TaskResponse:
        try:
            return TaskResponse.from_task(core.submit_goal(payload.goal))
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

    @router.get("/tasks", response_model=list[TaskResponse])
    def list_tasks(limit: int = 50) -> list[TaskResponse]:
        return [TaskResponse.from_task(task) for task in core.list_tasks(limit)]

    @router.get("/tasks/{task_id}", response_model=TaskResponse)
    def get_task(task_id: str) -> TaskResponse:
        try:
            return TaskResponse.from_task(core.get_task(task_id))
        except TaskNotFoundError as exc:
            raise HTTPException(status_code=404, detail="Task not found") from exc

    @router.post("/tasks/{task_id}/cancel", response_model=TaskResponse)
    def cancel_task(task_id: str) -> TaskResponse:
        try:
            return TaskResponse.from_task(core.cancel_task(task_id))
        except TaskNotFoundError as exc:
            raise HTTPException(status_code=404, detail="Task not found") from exc
        except TaskConflictError as exc:
            raise HTTPException(status_code=409, detail=str(exc)) from exc

    return router
