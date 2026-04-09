from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=60)
    firstname: str = Field(min_length=1, max_length=50)
    lastname: str = Field(min_length=1, max_length=50)
    patronymic: str | None = Field(min_length=1, max_length=50)

class UserUpdate(BaseModel):
    email: EmailStr
    firstname: str = Field(min_length=1, max_length=50)
    lastname: str = Field(min_length=1, max_length=50)
    patronymic: str | None = Field(max_length=50)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: int
    email: EmailStr
    firstname: str
    lastname: str
    patronymic: str | None = None
    is_active: bool

    class Config:
        from_attributes = True