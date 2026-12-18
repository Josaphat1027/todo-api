
from typing import TYPE_CHECKING
from sqlalchemy import String, DateTime,func,ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
import uuid
from app.database.base import Base
if TYPE_CHECKING:
    from app.modules.permissions_role.models.role import Role  
    from app.modules.todo.models.todo import Todo



class User(Base):
    __tablename__ = "users"
    id: Mapped[uuid.UUID] = mapped_column(primary_key= True, default=uuid.uuid4)
    role_id : Mapped[int] = mapped_column(ForeignKey("roles.id", ondelete="RESTRICT"), nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(200), nullable= False, unique=True)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime|None] = mapped_column(DateTime(timezone=True), server_onupdate=func.now(),nullable=True)
    role : Mapped["Role"] = relationship(
        "Role",
        back_populates="users"
    )
    
    todos : Mapped[list["Todo"]] = relationship(
        "Todo",
        back_populates="user",
        cascade="all, delete-orphan"
    )

