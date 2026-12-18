from sqlalchemy import select
from sqlalchemy.orm import Session
from uuid import UUID
from app.modules.users.models.user import User
from app.modules.permissions_role.models.role import Role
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

def get_all_users(db: Session):
    stmt = (
        select(User.name, Role.name )
        .join(User.role)
    )

    result = db.execute(stmt).all()
    return result



def delete_user(user_id: UUID, db: Session):
    user = get_user_by_id(db, user_id)
    db.delete(user)
    