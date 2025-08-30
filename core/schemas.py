from pydantic import BaseModel, EmailStr


class BaseUser(BaseModel):
    username: str
    password: str


class UserCreate(BaseUser):
    first_name: str
    last_name: str
    email: EmailStr


class UserLogin(BaseUser):
    ...


class UserRead(BaseModel):
    username: str
    email: EmailStr
    first_name: str
    last_name: str


class UserUpdate(BaseModel):
    username: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
