
from fastapi.testclient import TestClient

from src.diagnostic import app, ITEMS

client = TestClient(app)


def test_items() -> None:
    response = client.get("/items")

    assert response.status_code == 200
    assert response.json() == ITEMS

