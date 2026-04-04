import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../services/auth-service"))

from fastapi.testclient import TestClient  # noqa: E402
from main import app  # noqa: E402


@pytest.fixture()
def client():
    # Reset user store before each test to avoid state bleed
    if hasattr(app.state, "users_db"):
        app.state.users_db = {}
    with TestClient(app) as c:
        yield c


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_register_and_login(client):
    reg = client.post("/register", json={"username": "testuser", "password": "testpass"})
    assert reg.status_code == 200
    resp = client.post(
        "/login", data={"username": "testuser", "password": "testpass"}
    )
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_invalid_login(client):
    resp = client.post("/login", data={"username": "nobody", "password": "wrong"})
    assert resp.status_code == 401
