from pydantic import BaseModel, EmailStr, Field, validator
from datetime import date
from typing import Optional

class MemberBase(BaseModel):
    name: str
    age: int = Field(..., gt=15, description="Age must be greater than 15")
    phone: str
    email: EmailStr
    membership_type: str

class MemberCreate(MemberBase):
    password: str

class MemberUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = Field(None, gt=15)
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    membership_type: Optional[str] = None

class MemberResponse(MemberBase):
    id: int
    
    class Config:
        from_attributes = True