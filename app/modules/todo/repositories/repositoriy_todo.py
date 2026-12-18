from app.modules.todo.models.todo import Todo
from sqlalchemy.orm import Session

def create_todo(todo: Todo, db: Session) -> Todo:
    db.add(todo)
    db.flush()
    return todo