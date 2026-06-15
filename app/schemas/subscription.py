from pydantic import BaseModel, Field, validator
from datetime import date
from typing import Optional

class SubscriptionBase(BaseModel):
    member_id: int
    start_date: date
    end_date: date
    amount: float = Field(..., gt=0)

class SubscriptionCreate(SubscriptionBase):
    pass

class SubscriptionUpdate(BaseModel):
    status: Optional[str] = None

class SubscriptionResponse(SubscriptionBase):
    id: int
    status: str
    
    class Config:
        from_attributes = True
    
    @validator('end_date')
    def validate_dates(cls, v, values):
        if 'start_date' in values and v <= values['start_date']:
            raise ValueError('end_date must be after start_date')
        return v