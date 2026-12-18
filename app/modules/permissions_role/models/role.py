from typing import TYPE_CHECKING
from sqlalchemy import Integer, String, func, DateTime
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.database.base import Base
from datetime import datetime
from app.modules.permissions_role.models.permission_role import permissions_roles
if TYPE_CHECKING:
    from app.modules.permissions_role.models.permission import Permission
    from app.modules.users.models.user import User

class Role(Base):
    __tablename__= "roles"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, unique= True)
    description: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    users: Mapped[list["User"]] = relationship(
        "User",
        back_populates="role"
    )
    permissions: Mapped[list["Permission"]] = relationship(
        "Permission",
        secondary=permissions_roles,
        back_populates= "roles"
    )

    
