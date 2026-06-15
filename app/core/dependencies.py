from app.services.subscription_service import SubscriptionService
from sqlalchemy.orm import Session
from fastapi import Depends
from app.core.database import get_db

def update_subscription_status_background(db: Session = Depends(get_db)):
    """Background task to update subscription statuses"""
    SubscriptionService.update_subscription_status(db)