from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.subscription import SubscriptionCreate, SubscriptionResponse
from app.services.subscription_service import SubscriptionService
from app.middleware.auth import require_role

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])

@router.post("/", response_model=SubscriptionResponse, status_code=status.HTTP_201_CREATED)
def create_subscription(subscription: SubscriptionCreate, db: Session = Depends(get_db),
                        current_user=Depends(require_role(["admin", "trainer"]))):
    return SubscriptionService.create_subscription(db, subscription)

@router.get("/", response_model=List[SubscriptionResponse])
def get_subscriptions(db: Session = Depends(get_db),
                      current_user=Depends(require_role(["admin", "trainer"]))):
    return SubscriptionService.get_subscriptions(db)

@router.get("/{subscription_id}", response_model=SubscriptionResponse)
def get_subscription(subscription_id: int, db: Session = Depends(get_db),
                     current_user=Depends(require_role(["admin", "trainer", "member"]))):
    return SubscriptionService.get_subscription(db, subscription_id)