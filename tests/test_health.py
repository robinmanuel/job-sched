from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_ok_when_dependencies_up():
    with (
        patch("app.api.routes.health._check_database", return_value=True),
        patch("app.api.routes.health.check_redis_connection", return_value=True),
    ):
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "services": {"database": "up", "redis": "up"},
    }


def test_health_degraded_when_dependency_down():
    with (
        patch("app.api.routes.health._check_database", return_value=True),
        patch("app.api.routes.health.check_redis_connection", return_value=False),
    ):
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "degraded",
        "services": {"database": "up", "redis": "down"},
    }
