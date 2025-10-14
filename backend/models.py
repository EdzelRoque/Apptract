from sqlalchemy import Column, Integer, String, Boolean, Text, Date
from sqlalchemy.dialects.postgresql import ARRAY
from database import Base

class Job(Base) :
    __tablename__ = 'jobs'

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String, nullable=False)
    position = Column(String, nullable=False)
    url = Column(Text, nullable=True)
    description = Column(Text, nullable=True)
    status = Column(String, nullable=False, default="Applied")
    date_applied = Column(Date, nullable=True)
    notes = Column(Text, nullable=True)
    reminder_enabled = Column(Boolean, nullable=False, default=False)
    tags = Column(ARRAY(String), nullable=True)
