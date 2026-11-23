# test_app.py
from fastapi.testclient import TestClient

from itemizer.cli.main import ITEMS, app

client = TestClient(app)


def setup_function():
    ITEMS.clear()


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_create_and_list_items():
    created = client.post("/items", json={"name": "server-node"})
    assert created.status_code == 201
    assert created.json()["id"] == 1

    listed = client.get("/items")
    assert listed.status_code == 200
    assert len(listed.json()["items"]) == 1

def test_create_item_intentional_failure():
    res = client.post("/items", json={"name": "edge-case-node"})
    assert res.status_code == 201
    assert res.json()["id"] == 99