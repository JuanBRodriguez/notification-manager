from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.notification import NotificationChannel, NotificationStatus


class NotificationBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    channel: NotificationChannel
    recipient: str = Field(min_length=1, max_length=255)

    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)


class NotificationCreate(NotificationBase):
    pass


class NotificationUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    content: str | None = Field(default=None, min_length=1)
    channel: NotificationChannel | None = None
    recipient: str | None = Field(default=None, min_length=1, max_length=255)
    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)


class NotificationResponse(NotificationBase):
    id: int
    status: NotificationStatus
    sent_at: datetime | None
    delivery_detail: str | None
    created_at: datetime
    updated_at: datetime
    user_id: int
    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)
