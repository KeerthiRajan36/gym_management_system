from sqlalchemy import Column, Integer, String, Date, Float, Enum, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class TrainerAssignment(Base):
    __tablename__ = "trainer_assignments"
    
    id = Column(Integer, primary_key=True, index=True)
    trainer_id = Column(Integer, ForeignKey("trainers.id"), nullable=False)
    member_id = Column(Integer, ForeignKey("members.id"), nullable=False)
    assigned_at = Column(DateTime, default=datetime.utcnow)
    
    trainer = relationship("Trainer", back_populates="assignments")
    member = relationship("Member", back_populates="trainer_assignments")