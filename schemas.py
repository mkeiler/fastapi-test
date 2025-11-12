from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class EventRecordBase(BaseModel):
    academic_registration: str
    name: str
    event_date: datetime
    event_type: str
    message: Optional[str] = None


class EventRecordCreate(EventRecordBase):
    pass


class EventRecord(EventRecordBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
