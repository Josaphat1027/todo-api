from fastapi import APIRouter
from app.modules.authentication.routes import authentication
from app.modules.todo.routes import todo
from app.modules.users.routes import user

router  = APIRouter()

router.include_router(authentication.router)
router.include_router(todo.router)
router.include_router(user.router)
