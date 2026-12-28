from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_company_not_found() -> None:
    response = client.get("/companies/9999")
    assert response.status_code == 404


def test_invalid_id() -> None:
    response = client.get("/companies/abc")
    assert response.status_code == 422