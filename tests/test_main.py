from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["docs"] == "/docs"


def test_health() -> None:
    assert client.get("/healthz").json() == {"status": "ok"}


def test_items() -> None:
    assert len(client.get("/items").json()) == 2
    assert client.get("/items/1").json()["name"] == "Notebook"
    assert client.get("/items/999").status_code == 404
