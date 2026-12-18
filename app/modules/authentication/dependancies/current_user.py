from uuid import UUID

from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.database.dependance import get_db
from app.core.token import decode_token
from app.modules.users.repositories import user_repositories
from app.modules.users.exceptions import UserNotFoundException
from app.modules.users.exceptions import InvalidTokenException


bearer_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    user_id = decode_token(token, "access")

    if not user_id:
        raise InvalidTokenException()

    user = user_repositories.get_user_by_id(
        db,
        user_id
    )

    if not user:
        raise UserNotFoundException()

    return user