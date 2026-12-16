from fastapi import APIRouter
from app.modules.authentication.routes import authentication

router  = APIRouter()

router.include_router(authentication.router)
