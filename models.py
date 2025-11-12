from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime


class EventRecord(Base):
    __tablename__ = "event_records"

    id = Column(Integer, primary_key=True, index=True)
    academic_registration = Column(String, index=True)
    name = Column(String)
    event_date = Column(DateTime)
    event_type = Column(String)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
