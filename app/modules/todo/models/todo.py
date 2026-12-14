from sqlalchemy import String, Integer, DateTime, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base
import uuid

class Todo(Base):
    __tablename__ = "todo"
    id: Mapped[uuid.UUID] = mapped_column(uuid.uuid4, primary_key=True)
    user_id:Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))