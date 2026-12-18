from sqlalchemy import select
from app.modules.permissions_role.models.role import Role
from sqlalchemy.orm import Session


def get_user_role(db: Session) -> int:
    stmt = (
        select(Role.id).where(Role.name == "User")
    )
    result = db.execute(stmt)
    return result.scalar_one_or_none()


