from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database.dependance import get_db
from app.modules.users.schema.user import UserCreate, UserResponse
from app.modules.authentication.service import service_register_user
from app.modules.users.models.user import User

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/users", response_model=UserResponse, status_code= status.HTTP_201_CREATED)
def register_user(user: UserCreate, db: Session = Depends(get_db)) -> User:
    user_create= service_register_user.register_user(db, user)
    return user_create



