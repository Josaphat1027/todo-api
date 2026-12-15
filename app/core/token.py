from datetime import datetime, timedelta, timezone
from uuid import uuid4
from uuid import UUID
import jwt
from jwt.exceptions import InvalidTokenError, ExpiredSignatureError
from app.modules.users.exceptions import InvalidTokenException, ExpiredTokenException, InvalidCredentialsException

from app.core.config import settings


def create_access_token(user_id: UUID) -> str:
  

    now = datetime.now(timezone.utc)

    payload={
        "sub": str(user_id),
        "type": "access",
        "iat": now,
        "exp": now + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        ),
        "jti": str(uuid4())
    }

    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )


def create_refresh_token(user_id: UUID) -> str:

    now = datetime.now(timezone.utc)

    payload ={
        "sub": str(user_id),
        "type": "refresh",
        "iat": now,
        "exp": now + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        ),
        "jti": str(uuid4())
    }

    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )


def decode_token(token: str, expected_type: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )

        if expected_type and payload.get("type") != expected_type:
            raise InvalidTokenException()
        user_id = payload.get("sub")
        if not user_id:
            raise InvalidCredentialsException()
        try: 
            user_id = UUID(user_id)
        except ValueError:
            raise InvalidCredentialsException()
        return user_id

    except ExpiredSignatureError:
        raise ExpiredTokenException()
    except InvalidTokenError:
        raise InvalidTokenException()
    


def renew_access_token(refresh_token: str) -> str:
    payload = decode_token(
        refresh_token,
        expected_type="refresh"
    )
    
    user_id = payload.get("sub")
    if not user_id:
        raise InvalidCredentialsException()
    try:
        user_id = UUID(user_id)
    except ValueError:
        raise InvalidCredentialsException()
  
    return create_access_token(user_id)