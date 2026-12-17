from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security.auth import get_current_user

from app.modules.users.models import User
from app.modules.permissions.models import Permission


def require_permission(*permissions: str, require_all: bool = True):

    def permission_checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):

        user_permissions = (
            db.query(Permission.name)
            .join(Permission.roles)
            .join(User.role)
            .filter(User.id == current_user.id)
            .filter(Permission.name.in_(permissions))
            .all()
        )

        granted_permissions = {permission[0] for permission in user_permissions}

        if require_all:
            authorized = set(permissions).issubset(granted_permissions)
        else:
            authorized = bool(granted_permissions)

        if not authorized:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied"
            )

        return current_user

    return permission_checker