from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# What the user sends when CREATING a task
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None


# What the user sends when UPDATING a task
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


# What the API sends BACK in responses
class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime

    class Config:
        from_attributes = True  # allows reading from SQLAlchemy model
