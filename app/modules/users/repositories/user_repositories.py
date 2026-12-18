from sqlalchemy import select
from sqlalchemy.orm import Session
from uuid import UUID
from app.modules.users.models.user import User


def get_user_by_email(db: Session, email: str) -> User | None:
    stmt = select(User).where(User.email == email)

    result = db.scalars(stmt).one_or_none()
    return result 

def get_user_by_id(db: Session, user_id: UUID) -> User:
    stmt = (
        select(User)
        .where(User.id==user_id)
    )
    result = db.scalars(stmt).one_or_none()
    return result


def create_user(db: Session, user: User) -> User:
    db.add(user)
    db.flush()

    return user