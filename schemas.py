from pydantic import BaseModel
from typing import Optional


class StudentBase(BaseModel):
    name: str
    age: int
    grade: str


class StudentCreate(StudentBase):
    """Schema for creating a new student."""
    pass


class StudentUpdate(BaseModel):
    """Schema for updating a student – all fields optional."""
    name: Optional[str] = None
    age: Optional[int] = None
    grade: Optional[str] = None


class StudentResponse(StudentBase):
    """Schema returned to the client."""
    id: int

    class Config:
        from_attributes = True
