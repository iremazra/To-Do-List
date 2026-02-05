from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ToDoBase(BaseModel):
    title: str
    description: Optional[str] = None

class ToDoCreate(ToDoBase):
    pass

class ToDoOut(ToDoBase):
    id: int
    owner_username: str
    created_at: datetime

    class Config:
        from_attributes = True 


