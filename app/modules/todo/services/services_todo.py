from sqlalchemy.orm import Session
from app.modules.users.models.user import User
from app.modules.todo.models.todo import Todo
from app.modules.todo.schema.todo import TodoCreate, TodoUpdate
from app.modules.todo.repositories import repositoriy_todo
from uuid import UUID
from app.modules.todo.exceptions import TodoNotFoundException
from app.modules.permissions_role.exceptions import ForbiddenException


def create_todo(data: TodoCreate, user: User, db: Session) -> Todo:
    data_dict = data.model_dump(exclude_unset=True)
    data_dict["user_id"] = user.id
    todo = Todo(
        **data_dict
    )
    try:
      created_todo = repositoriy_todo.create_todo(todo,db)
      db.commit()
      return created_todo
    except Exception:
      db.rollback()
      raise
    
    

def update_todo(data: TodoUpdate, todo_id: UUID ,user: User, db: Session):
   data_dict = data.model_dump(exclude_unset=True)
   
   todo = repositoriy_todo.get_todo_by_id(todo_id,db)

   if not todo:
      raise TodoNotFoundException()
   if user.id != todo.user_id:
      raise ForbiddenException()
   for key, value in data_dict.items():
      if key not in ("id"):
       setattr(todo,key,value)
   try: 
      db.commit()
      db.refresh(todo)
      return todo
   except Exception:
      db.rollback()
      raise
      
   
   

def get_todo(user: User, todo_id: UUID, db: Session):
   todo = repositoriy_todo.get_todo_by_id(todo_id,db)
   if todo.id != user.id:
      raise ForbiddenException()
   return todo

def get_all_todos(user: User, db: Session):
   todos = repositoriy_todo.get_all_todos(user.id,db)
   return todos
   
   
def delete_todo(user: User, todo_id: UUID,db: Session):
   todo = repositoriy_todo.get_todo_by_id(todo_id, db)

   if not todo:
      raise TodoNotFoundException()
   
   if todo.user_id != user.id:
      raise ForbiddenException()
   try:
    db.delete(todo)
    db.commit()
   except Exception:
      db.rollback()
      raise
 

     