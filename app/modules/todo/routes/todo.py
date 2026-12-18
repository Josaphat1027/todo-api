from fastapi import APIRouter, Depends, status
from app.database.dependance import get_db
from app.modules.permisions_role.dependance.require_permission import require_permission
from app.modules.users.models.user import User
from sqlalchemy.orm import Session
from app.modules.todo.schema.todo import TodoCreate, TodoResponse
from app.modules.todo.services import services_todo


router = APIRouter(prefix="/todo", tags=["todo"])

@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(data: TodoCreate, current_user: User = Depends(require_permission("todo:create",require_all=True)), db: Session = Depends(get_db) ):
    todo = services_todo.create_todo(data, current_user,db)
    return todo
