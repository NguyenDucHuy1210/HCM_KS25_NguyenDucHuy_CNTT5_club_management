from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.models.activity import enum_priority, enum_status


class ActivityBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=5000)
    due_date: datetime | None = None
    priority: enum_priority = enum_priority.MEDIUM


class ActivityCreate(ActivityBase):
    assignee_id: int | None = None


class ActivityUpdate(BaseModel):

    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=5000)
    due_date: datetime | None = None
    priority: enum_priority | None = None
    status: enum_status | None = None
    assignee_id: int | None = None


class ActivityResponse(ActivityBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    club_id: int
    assignee_id: int | None
    status: enum_status
    created_at: datetime


class ActivityListResponse(BaseModel):
    total: int
    page: int
    size: int
    items: list[ActivityResponse]



class CommentCreate(BaseModel):
    content: str = Field(min_length=1, max_length=3000)


class CommentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    activity_id: int
    user_id: int
    content: str
    created_at: datetime



class AttachmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    activity_id: int
    uploaded_by_id: int
    file_name: str
    content_type: str
    size_bytes: int
    created_at: datetime
