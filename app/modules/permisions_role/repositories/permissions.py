from sqlalchemy.orm import Session
from sqlalchemy import select
from app.modules.permisions_role.models.permission import Permission

def get_user_permission(db: Session, permission: tuple):
    stmt =(
        select(Permission.name)
        .join()
    )