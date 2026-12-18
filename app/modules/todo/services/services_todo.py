from sqlalchemy.orm import Session
from app.modules.users.models.user import User
from app.modules.todo.models.todo import Todo
from app.modules.todo.schema.todo import TodoCreate
from app.modules.todo.repositories import repositoriy_todo

def create_todo(data: TodoCreate, user: User, db: Session) -> Todo:
    data_dict = data.model_dump()
    data_dict["user_id"] = user.id
    todo = Todo(
        **data_dict
    )
    try:
      created_todo = repositoriy_todo.create_todo(todo,db)
      db.commit()
      return created_todo
    except:
       db.rollback()
    
    





     