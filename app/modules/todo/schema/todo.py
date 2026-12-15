from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


class TodoCreate(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    description: str = Field(min_length=1)
    priority: int = Field(default=1, ge=1, le=5)

    @field_validator("title", "description", mode="before")
    @classmethod
    def clean_strings(cls, value):
        if isinstance(value, str):
            value = " ".join(value.split()).lower()
        return value


class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=200)
    description: str | None = Field(default=None, min_length=1)
    priority: int | None = Field(default=None, ge=1, le=5)
    completed: bool | None = None

    @field_validator("title", "description", mode="before")
    @classmethod
    def clean_strings(cls, value):
        if isinstance(value, str):
            value = " ".join(value.split()).lower()
        return value


class TodoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    title: str
    description: str
    priority: int
    completed: bool
    created_at: datetime
    updated_at: datetime | None = None
