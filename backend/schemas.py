from pydantic import BaseModel, HttpUrl, ConfigDict, Field     # lets us declare "schemas" that validate JSON in and out
from typing import List, Optional                     # lets us decalre "schemas" that validate JSON in and out
from datetime import date


# pydantic models for every response that we have -- allows us to validate input and responses

class JobBase(BaseModel):
    company: str
    position: str
    url: Optional[str] = None
    description: Optional[str] = None
    status: str = "Applied"
    date_applied: Optional[date] = None
    notes: Optional[str] = None
    reminder_enabled: bool = False
    tags: List[str] = Field(default_factory=list)

class JobCreate(JobBase):
    pass

class Job(JobBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

class JobUpdate(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    url: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    date_applied: Optional[date] = None
    notes: Optional[str] = None
    reminder_enabled: Optional[bool] = None
    tags: Optional[List[str]] = None