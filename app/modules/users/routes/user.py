from fastapi import APIRouter, Depends,status
from app.modules.users.schema.user import UserRoleResponse
from app.modules.users.services import service_user
from sqlalchemy.orm import Session
from app.modules.permissions_role.dependance.require_permission import require_permission
from app.database.dependance import get_db
from uuid import UUID

router = APIRouter(prefix="/user",tags=["users"])


@router.get("/", response_model=list[UserRoleResponse], dependencies=[Depends(require_permission("user:read", require_all=True))],status_code=status.HTTP_200_OK)
def get_all_users(db: Session = Depends(get_db)):
    result = service_user.get_all_users(db)
    return result

@router.delete("/{user_id}", status_code=204, dependencies=[Depends(require_permission("user:delete", require_all=True))])
def delete_user(user_id: UUID, db: Session = Depends(get_db)):
    service_user.delete_user(user_id,db)
