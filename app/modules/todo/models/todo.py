from typing import TYPE_CHECKING
from sqlalchemy import String, Integer, DateTime, func, ForeignKey, Boolean, CheckConstraint, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base
import uuid
from datetime import datetime
if TYPE_CHECKING:
    from app.modules.users.models.user import User


class Todo(Base):
    __tablename__ = "todos"
    id: Mapped[uuid.UUID] = mapped_column(default=uuid.uuid4, primary_key=True)
    user_id:Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description : Mapped[str] = mapped_column(Text,nullable=False)
    priority: Mapped[int] = mapped_column(Integer, nullable=False ,server_default="1")
    completed: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default="false")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime|None] = mapped_column(DateTime(timezone=True), server_onupdate=func.now(), nullable=True)
    __table_args__=(
        CheckConstraint("priority >= 1 AND priority <= 5", name="ck_priority_range"),
    )
    user: Mapped["User"] = relationship(
        "User",
        back_populates="todos"
    )