from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    email: EmailStr
    hashed_password: str

    @field_validator("name", "email", mode="before")
    @classmethod
    def clean_strings(cls, value):
        
        if isinstance(value, str):
            value = " ".join(value.split()).lower()
        return value


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=200)
    email: EmailStr | None = None

    @field_validator("name", "email", mode="before")
    @classmethod
    def clean_strings(cls, value):
        if isinstance(value, str):
            value = " ".join(value.split()).lower()
        return value


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    role_id: int
    name: str
    email: EmailStr
    created_at: datetime
    updated_at: datetime | None = None



class UserRoleResponse(BaseModel):
    name: str
    role: str

