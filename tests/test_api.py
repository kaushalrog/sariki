from fastapi.testclient import TestClient

from vaanilab.main import app


def test_health_includes_version():
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["version"] == "0.1.0"
