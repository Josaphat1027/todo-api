from sqlalchemy.orm import Session
from sqlalchemy import select
from app.modules.permissions_role.models.permission import Permission
from app.modules.users.models.user import User
from app.modules.permissions_role.models.role import Role
from uuid import UUID
def get_user_permission(permission: tuple, db: Session , user_id: UUID):
    stmt = (

    select(Permission.name)

    .select_from(User)

    .join(User.role)

    .join(Role.permissions)

    .where(User.id == user_id)

    .where(Permission.name.in_(permission))

)
    result = db.scalars(stmt).all()
    return result