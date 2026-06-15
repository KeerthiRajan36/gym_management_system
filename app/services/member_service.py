from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.member import Member
from app.models.user import User ,UserRole
from app.schemas.member import MemberCreate, MemberUpdate
from app.services.auth_service import get_password_hash

class MemberService:
    @staticmethod
    def create_member(db: Session, member: MemberCreate):
        # Check if email exists
        existing_member = db.query(Member).filter(
            Member.email == member.email
        ).first()
        if existing_member:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        existing_user = db.query(User).filter(
            User.email == member.email
        ).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create user
        db_user = User(
            email=member.email,
            password=get_password_hash(member.password),
            role=UserRole.MEMBER
        )
        db.add(db_user)
        db.flush()
        
        # Create member
        db_member = Member(
            name=member.name,
            age=member.age,
            phone=member.phone,
            email=member.email,
            membership_type=member.membership_type,
            user_id=db_user.id
        )
        db.add(db_member)
        db.commit()
        db.refresh(db_member)
        return db_member
    
    @staticmethod
    def get_members(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Member).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_member(db: Session, member_id: int):
        member = db.query(Member).filter(Member.id == member_id).first()
        if not member:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Member not found"
            )
        return member
    
    @staticmethod
    def update_member(db: Session, member_id: int, member_update: MemberUpdate):
        member = MemberService.get_member(db, member_id)
        
        update_data = member_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(member, field, value)
        
        db.commit()
        db.refresh(member)
        return member
    
    @staticmethod
    def delete_member(db: Session, member_id: int):
        member = MemberService.get_member(db, member_id)
        db.delete(member)
        db.commit()
        return {"message": "Member deleted successfully"}