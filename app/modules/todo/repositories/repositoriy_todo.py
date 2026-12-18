from app.modules.todo.models.todo import Todo
from sqlalchemy.orm import Session
from uuid import UUID
from sqlalchemy import select

def create_todo(todo: Todo, db: Session) -> Todo:
    db.add(todo)
    db.flush()
    return todo

def get_todo_by_id(todo_id: UUID, db: Session):
    stmt = (
        select(Todo)
        .where(Todo.id == todo_id)
    )
    result = db.scalars(stmt).one_or_none()
    return result


def get_all_todos(user_id: UUID, db: Session):
    stmt = (
        select(Todo)
        .where(Todo.user_id == user_id)
    )
    result = db.scalars(stmt).all()
    return result