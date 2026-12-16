from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.models.user import User


def get_user_by_email(db: Session, email: str) -> User | None:
    stmt = select(User).where(User.email == email)

    result = db.scalars(stmt).one_or_none()
    return result 


def create_user(db: Session, user: User) -> User:
    db.add(user)
    db.flush()

    return user