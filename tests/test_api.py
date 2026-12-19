from fastapi.testclient import TestClient

from shiva_ai.config import Settings
from shiva_ai.main import create_app


def test_health_and_capabilities(tmp_path):
    app = create_app(Settings(database_path=tmp_path / "api.sqlite3"))
    client = TestClient(app)

    health = client.get("/health")
    capabilities = client.get("/api/v1/capabilities")

    assert health.status_code == 200
    assert health.json()["product"] == "Shiva AI"
    assert capabilities.status_code == 200
    statuses = {item["id"]: item["status"] for item in capabilities.json()["capabilities"]}
    assert statuses["task_execution"] == "planned"


def test_task_api_create_list_and_cancel(tmp_path):
    app = create_app(Settings(database_path=tmp_path / "api.sqlite3"))
    client = TestClient(app)

    created = client.post("/api/v1/tasks", json={"goal": "Research model APIs"})
    assert created.status_code == 201
    task_id = created.json()["id"]

    listed = client.get("/api/v1/tasks")
    assert listed.status_code == 200
    assert listed.json()[0]["id"] == task_id

    cancelled = client.post(f"/api/v1/tasks/{task_id}/cancel")
    assert cancelled.status_code == 200
    assert cancelled.json()["status"] == "cancelled"


def test_unknown_task_returns_404(tmp_path):
    app = create_app(Settings(database_path=tmp_path / "api.sqlite3"))
    client = TestClient(app)

    response = client.get("/api/v1/tasks/does-not-exist")

    assert response.status_code == 404
