from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.trainer import Trainer
from app.models.member import Member
from app.models.trainer_assign import TrainerAssignment
from app.models.user import User,UserRole
from app.schemas.trainer import TrainerCreate, TrainerUpdate
from app.services.auth_service import get_password_hash

class TrainerService:
    @staticmethod
    def create_trainer(db: Session, trainer: TrainerCreate):
        # Check if email exists
        existing_trainer = db.query(Trainer).filter(
            Trainer.name == trainer.name
        ).first()
        
        existing_user = db.query(User).filter(
            User.email == trainer.email
        ).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create user
        db_user = User(
            email=trainer.email,
            password=get_password_hash(trainer.password),
            role=UserRole.TRAINER
        )
        db.add(db_user)
        db.flush()
        
        # Create trainer
        db_trainer = Trainer(
            name=trainer.name,
            specialization=trainer.specialization,
            experience=trainer.experience,
            user_id=db_user.id
        )
        db.add(db_trainer)
        db.commit()
        db.refresh(db_trainer)
        return db_trainer
    
    @staticmethod
    def get_trainers(db: Session):
        return db.query(Trainer).all()
    
    @staticmethod
    def get_trainer(db: Session, trainer_id: int):
        trainer = db.query(Trainer).filter(Trainer.id == trainer_id).first()
        if not trainer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Trainer not found"
            )
        return trainer
    
    @staticmethod
    def update_trainer(db: Session, trainer_id: int, trainer_update: TrainerUpdate):
        trainer = TrainerService.get_trainer(db, trainer_id)
        
        update_data = trainer_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(trainer, field, value)
        
        db.commit()
        db.refresh(trainer)
        return trainer
    
    @staticmethod
    def delete_trainer(db: Session, trainer_id: int):
        trainer = TrainerService.get_trainer(db, trainer_id)
        db.delete(trainer)
        db.commit()
        return {"message": "Trainer deleted successfully"}
    
    @staticmethod
    def assign_trainer_to_member(db: Session, trainer_id: int, member_id: int):
        # Check if trainer exists
        trainer = TrainerService.get_trainer(db, trainer_id)
        # Check if member exists
        from app.services.member_service import MemberService
        member = MemberService.get_member(db, member_id)
        
        # Check if already assigned
        existing_assignment = db.query(TrainerAssignment).filter(
            TrainerAssignment.trainer_id == trainer_id,
            TrainerAssignment.member_id == member_id
        ).first()
        
        if existing_assignment:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Trainer already assigned to this member"
            )
        
        assignment = TrainerAssignment(
            trainer_id=trainer_id,
            member_id=member_id
        )
        db.add(assignment)
        db.commit()
        db.refresh(assignment)
        return {"message": f"Trainer {trainer.name} assigned to member {member.name}"}
    
    @staticmethod
    def get_trainer_members(db: Session, trainer_id: int):
        trainer = TrainerService.get_trainer(db, trainer_id)
        assignments = db.query(TrainerAssignment).filter(
            TrainerAssignment.trainer_id == trainer_id
        ).all()
        
        members = []
        for assignment in assignments:
            member = db.query(Member).filter(
                Member.id == assignment.member_id
            ).first()
            if member:
                members.append(member)
        
        return members