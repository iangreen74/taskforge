"""Tests for TaskForge."""
import pytest

from app import create_app, db


@pytest.fixture
def app():
    app = create_app(database_uri="sqlite:///:memory:")
    app.config["TESTING"] = True
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


def register_and_login(client, email="test@example.com", password="hunter2"):
    client.post("/register", data={"email": email, "password": password})
    return client


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "healthy"


def test_register_and_login(client):
    r = client.post("/register", data={"email": "new@example.com", "password": "secret123"})
    assert r.status_code == 302
    r = client.get("/logout", follow_redirects=False)
    r = client.post("/login", data={"email": "new@example.com", "password": "secret123"})
    assert r.status_code == 302


def test_register_duplicate_email_fails(client):
    client.post("/register", data={"email": "dup@example.com", "password": "secret123"})
    r = client.post("/register", data={"email": "dup@example.com", "password": "other"})
    assert b"already registered" in r.data.lower()


def test_create_and_list_task(client):
    register_and_login(client)
    r = client.post(
        "/api/tasks",
        json={"title": "Buy milk"},
    )
    assert r.status_code == 201
    r = client.get("/api/tasks")
    tasks = r.get_json()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Buy milk"
    assert tasks[0]["completed"] is False


def test_complete_task(client):
    register_and_login(client)
    r = client.post("/api/tasks", json={"title": "Write tests"})
    task_id = r.get_json()["id"]
    r = client.patch(f"/api/tasks/{task_id}", json={"completed": True})
    assert r.get_json()["completed"] is True


def test_delete_task(client):
    register_and_login(client)
    r = client.post("/api/tasks", json={"title": "Remove this"})
    task_id = r.get_json()["id"]
    r = client.delete(f"/api/tasks/{task_id}")
    assert r.status_code == 204
    r = client.get("/api/tasks")
    assert r.get_json() == []


def test_unauthenticated_api_returns_401(client):
    r = client.get("/api/tasks")
    assert r.status_code == 401
