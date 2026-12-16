from fastapi import APIRouter, Depends, status, Response, Cookie
from sqlalchemy.orm import Session
from app.database.dependance import get_db
from app.modules.users.schema.user import UserCreate, UserResponse
from app.modules.authentication.service import service_register_user, service_login
from app.modules.users.models.user import User
from app.modules.authentication.schema.user_login import UserLogin, AccessTokenResponse


router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/users", response_model=UserResponse, status_code= status.HTTP_201_CREATED)
def register_user(user: UserCreate, db: Session = Depends(get_db)) -> User:
    user_create= service_register_user.register_user(db, user)
    return user_create



@router.post("/login", response_model=AccessTokenResponse, status_code= 201)
def login(data: UserLogin, response: Response, db: Session = Depends(get_db)):
    token = service_login.login_user(db, data)
    response.set_cookie(
        key="refresh_token",
        value= token["refresh_token"],
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=7*24*60*60,
        path="/auth/refresh"
    )
    return {
        "access_token": token["access_token"],
        "token_type": "Bearer"
    }



@router.post("/refresh", response_model=AccessTokenResponse, status_code= status.HTTP_201_CREATED)
def renew_acces_token(refresh_token: str|None = Cookie(default=None)):
    access_token = service_login.renew_access_token(refresh_token)
    return {
        "access_token" : access_token,
        "token_type" : "Bearer"
    }