from sqlalchemy import Table, Column, ForeignKey
from app.database.base import Base

permissions_roles = Table(
    "permissions_roles",
    Base.metadata,
    Column("role_id", ForeignKey("roles.id"), primary_key= True),
    Column("permission_id",ForeignKey("permissions.id"), primary_key=True)
)