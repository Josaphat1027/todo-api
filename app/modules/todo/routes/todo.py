from fastapi import APIRouter, Depends, status
from app.database.dependance import get_db
from app.modules.permissions_role.dependance.require_permission import require_permission
from app.modules.users.models.user import User
from sqlalchemy.orm import Session
from app.modules.todo.schema.todo import TodoCreate, TodoResponse, TodoUpdate
from app.modules.todo.services import services_todo
from uuid import UUID

router = APIRouter(prefix="/todo", tags=["todo"])

@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(data: TodoCreate, current_user: User = Depends(require_permission("todo:create",require_all=True)), db: Session = Depends(get_db) ):
    todo = services_todo.create_todo(data, current_user,db)
    return todo
@router.patch("/{todo_id}", response_model=TodoResponse, status_code=200)
def update_todo(todo_id: UUID, todo: TodoUpdate, current_user: User = Depends(require_permission("todo:update", require_all=True)),db: Session = Depends(get_db)):
    todo = services_todo.update_todo(todo, todo_id,current_user,db)
    return todo

@router.get("/" ,response_model=list[TodoResponse], status_code=200)
def get_all_todos(current_user: User = Depends(require_permission("todo:read", require_all=True)), db: Session = Depends(get_db)):
    todos = services_todo.get_all_todos(current_user,db)
    return todos

@router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id: UUID, current_user: User = Depends(require_permission("todo:delete", require_all=True)), db: Session = Depends(get_db)):
    services_todo.delete_todo(current_user, todo_id,db)
