from pydantic import BaseModel, Field
from typing import Optional


class StudentCreate(BaseModel):
    name: str
    age: int
    course: str


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    course: Optional[str] = None


class StudentResponse(BaseModel):
    id: str
    name: str
    age: int
    course: str