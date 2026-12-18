from sqlalchemy.orm import Session
from app.modules.users.repositories import user_repositories
from app.modules.users.schema.user import UserRoleResponse
from uuid import UUID


def get_all_users(db: Session):
    users = user_repositories.get_all_users(db)
    resutl = [UserRoleResponse(name=user[0], role= user[1]) for user in users]
    return resutl
    


def delete_user(user_id: UUID, db: Session):
    try:
        user_repositories.delete_user(user_id, db)
        db.commit()
    except Exception:
        db.rollback()
        raise

