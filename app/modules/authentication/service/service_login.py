from sqlalchemy.orm import Session
from app.core.security import verify_password
from app.core.token import create_access_token, create_refresh_token
from app.modules.users.repositories import user_repositories
from app.modules.users.exceptions import InvalidCredentialsException
from app.modules.authentication.schema.user_login import UserLogin
from app.core import token
def login_user(db: Session, data: UserLogin) -> dict:

    user = user_repositories.get_user_by_email(
        db,
        data.email
    )

    if not user:
        raise InvalidCredentialsException()

    is_password_valid = verify_password(
        data.password,
        user.hashed_password
    )

    if not is_password_valid:
        raise InvalidCredentialsException()

    access_token = create_access_token(user.id)
    expire_date, refresh_token = create_refresh_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "refresh_token" : refresh_token,
        "expire_date_refresh_token": expire_date
    }



def renew_access_token(refresh_token: str|None) -> str:
    refresh_token = token.renew_access_token(refresh_token)
    return refresh_token
