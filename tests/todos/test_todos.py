
from sqlalchemy import select

from app.modules.todo.models.todo import Todo

def test_create_todo(require_role_client, db_session):
    client = require_role_client("todo:create")
    payload = {
        "title": "Learn pytest",
        "description": "Understand FastAPI testing",
        "priority": 3
    }

    response = client.post(
        "/todo/",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "learn pytest"
    assert data["description"] == "understand fastapi testing"
    assert data["priority"] == 3
    assert data["completed"] is False

    todo = db_session.scalars(
        select(Todo).where(Todo.id == data["id"])
    ).first()

    assert todo is not None
    assert todo.title == "learn pytest"
    assert todo.priority == 3
    