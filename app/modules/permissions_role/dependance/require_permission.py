from fastapi import Depends
from sqlalchemy.orm import Session
from app.modules.permissions_role.repositories.permissions import get_user_permission
from app.modules.permissions_role.exceptions   import ForbiddenException
from app.database.dependance import get_db
from app.modules.authentication.dependancies.current_user import get_current_user
from app.modules.users.models.user import User



def require_permission(*permissions: str, require_all: bool = True):

    def permission_checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
      
        user_permissions = get_user_permission(permissions,db,current_user.id)
        
        
        granted_permissions = {permission for permission in user_permissions}

        if require_all:
            authorized = set(permissions).issubset(granted_permissions)
        else:
            authorized = bool(granted_permissions)

        if not authorized:
            raise ForbiddenException()
        return current_user

    return permission_checker