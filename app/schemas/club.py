from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.models.club import enum_role
from app.schemas.user import UserResponse

class ClubBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=5000)

class ClubCreate(ClubBase):
    pass

class ClubUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=5000)

class ClubResponse(ClubBase):

    id: int
    owner_id: int
    created_at: datetime
    member_count: int | None = None
    model_config = ConfigDict(from_attributes=True)

class ClubListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[ClubResponse]

class ClubMemberAdd(BaseModel):
    user_id: int
    role: enum_role = enum_role.MEMBER

class ClubMemberResponse(BaseModel):

    id: int
    club_id: int
    user_id: int
    role: enum_role
    joined_at: datetime
    user: UserResponse | None = None
    model_config = ConfigDict(from_attributes=True)
