from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import date
from app.models.subscription import Subscription
from app.schemas.subscription import SubscriptionCreate

class SubscriptionService:
    @staticmethod
    def create_subscription(db: Session, subscription: SubscriptionCreate):
        # Validate dates
        if subscription.end_date <= subscription.start_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="End date must be after start date"
            )
        
        # Check if member exists
        from app.services.member_service import MemberService
        member = MemberService.get_member(db, subscription.member_id)
        
        # Check for existing active subscription
        existing_active = db.query(Subscription).filter(
            Subscription.member_id == subscription.member_id,
            Subscription.status == "Active"
        ).first()
        
        if existing_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Member already has an active subscription"
            )
        
        db_subscription = Subscription(
            member_id=subscription.member_id,
            start_date=subscription.start_date,
            end_date=subscription.end_date,
            amount=subscription.amount,
            status="Active" if subscription.end_date >= date.today() else "Expired"
        )
        db.add(db_subscription)
        db.commit()
        db.refresh(db_subscription)
        return db_subscription
    
    @staticmethod
    def get_subscriptions(db: Session):
        return db.query(Subscription).all()
    
    @staticmethod
    def get_subscription(db: Session, subscription_id: int):
        subscription = db.query(Subscription).filter(
            Subscription.id == subscription_id
        ).first()
        if not subscription:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Subscription not found"
            )
        return subscription
    
    @staticmethod
    def update_subscription_status(db: Session):
        # Auto-update expired subscriptions
        today = date.today()
        expired_subs = db.query(Subscription).filter(
            Subscription.end_date < today,
            Subscription.status == "Active"
        ).all()
        
        for sub in expired_subs:
            sub.status = "Expired"
        
        if expired_subs:
            db.commit()