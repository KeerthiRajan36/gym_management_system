from pydantic import BaseModel, Field
from typing import Optional

class TrainerBase(BaseModel):
    name: str
    specialization: str
    experience: int = Field(..., ge=0)

class TrainerCreate(TrainerBase):
    email: str
    password: str

class TrainerUpdate(BaseModel):
    name: Optional[str] = None
    specialization: Optional[str] = None
    experience: Optional[int] = Field(None, ge=0)

class TrainerResponse(TrainerBase):
    id: int
    
    class Config:
        from_attributes = True