import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import main


@pytest.fixture
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    db_file = tmp_path / "test.db"
    conn = sqlite3.connect(db_file)
    conn.execute(
        "CREATE TABLE companies (id INTEGER PRIMARY KEY, name TEXT NOT NULL, city TEXT)"
    )
    conn.execute("INSERT INTO companies (name, city) VALUES ('Acme AI', 'London')")
    conn.execute("INSERT INTO companies (name, city) VALUES ('DataWorks', 'Leeds')")
    conn.commit()
    conn.close()
    monkeypatch.setattr(main, "DB_PATH", str(db_file))
    return TestClient(main.app)


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_companies(client: TestClient) -> None:
    response = client.get("/companies")
    assert response.status_code == 200
    assert [c["name"] for c in response.json()] == ["Acme AI", "DataWorks"]


def test_get_company(client: TestClient) -> None:
    response = client.get("/companies/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Acme AI", "city": "London"}


def test_company_not_found(client: TestClient) -> None:
    assert client.get("/companies/9999").status_code == 404


def test_invalid_id(client: TestClient) -> None:
    assert client.get("/companies/abc").status_code == 422


def test_create_company(client: TestClient) -> None:
    response = client.post("/companies", json={"name": "Test Co", "city": "York"})
    assert response.status_code == 201
    new_id = response.json()["id"]
    assert client.get(f"/companies/{new_id}").status_code == 200


def test_create_company_missing_name(client: TestClient) -> None:
    response = client.post("/companies", json={"city": "York"})
    assert response.status_code == 422


def test_create_company_empty_name(client: TestClient) -> None:
    response = client.post("/companies", json={"name": "", "city": "York"})
    assert response.status_code == 422
