import os
import pytest
from app import create_app, db
from app.models import Note

@pytest.fixture
def client():
    os.environ["DATABASE_URL"] = "sqlite:///:memory:"
    app = create_app()
    app.config["TESTING"] = True

    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.drop_all()

def test_create_note(client):
    res = client.post("/notes", json={"title": "Test", "content": "Hello"})
    assert res.status_code == 201
    data = res.get_json()
    assert data["title"] == "Test"
    assert data["content"] == "Hello"
    assert "id" in data

def test_get_notes(client):
    client.post("/notes", json={"title": "Note 1", "content": "Content 1"})
    res = client.get("/notes")

