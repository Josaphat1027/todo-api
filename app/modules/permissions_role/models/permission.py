from typing import TYPE_CHECKING
from sqlalchemy import Integer, String, func, DateTime
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.database.base import Base
from datetime import datetime
from app.modules.permissions_role.models.permission_role import permissions_roles
if TYPE_CHECKING:
    from app.modules.permissions_role.models.role import Role

class Permission(Base):
    __tablename__= "permissions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    roles: Mapped[list["Role"]] = relationship(
        "Role",
        secondary=permissions_roles,
        back_populates="permissions"
    )
