from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator
from app.models.user import enum_role

class UserBase(BaseModel):
    email: EmailStr = Field(min_length=5, max_length=255) 
    full_name: str = Field(min_length=1, max_length=255)


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128, description= "Mật khẩu phải tối thiểu 8 kí tự")
    role: enum_role = enum_role.USER

class UserUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=255)
    is_active: bool | None = None

class UserResponse(UserBase):
    id: int
    role: enum_role
    is_active: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class UserListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[UserResponse]

