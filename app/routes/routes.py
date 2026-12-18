from fastapi import APIRouter
from app.modules.authentication.routes import authentication
from app.modules.todo.routes import todo

router  = APIRouter()

router.include_router(authentication.router)
router.include_router(todo.router)
