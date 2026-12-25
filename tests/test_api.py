from fastapi.testclient import TestClient

from vaanilab.main import app


def test_cases_listing_returns_seed_corpus():
    response = TestClient(app).get("/cases")
    assert response.status_code == 200
    assert response.json()[0]["case_id"] == "ta-native-001"


def test_case_lookup_returns_requested_case():
    response = TestClient(app).get("/cases/ta-native-001")
    assert response.status_code == 200
    assert response.json()["language_code"] == "ta-IN"


def test_case_lookup_rejects_unknown_case():
    response = TestClient(app).get("/cases/does-not-exist")
    assert response.status_code == 404


def test_ratings_listing_is_empty_without_results_file(tmp_path, monkeypatch):
    import vaanilab.main as main
    monkeypatch.setattr(main, "load_ratings", lambda: [])
    response = TestClient(app).get("/ratings")
    assert response.status_code == 200
    assert response.json() == []


def test_health_includes_version():
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["version"] == "0.1.0"
