from pydantic import BaseModel, ConfigDict, EmailStr, field_validator


class UserLogin(BaseModel):

    model_config = ConfigDict(

        str_strip_whitespace=True,

        extra="forbid"

    )

    email: EmailStr

    password: str

    @field_validator("email", mode="before")

    @classmethod

    def normalize_email(cls, value):

        if isinstance(value, str):

            return value.strip().lower()

        return value




class AccessTokenResponse(BaseModel):
    access_token: str
    token_type: str
    model_config = ConfigDict(from_attributes=True)