from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.trainer import TrainerCreate, TrainerUpdate, TrainerResponse
from app.schemas.member import MemberResponse
from app.services.trainer_service import TrainerService
from app.middleware.auth import require_role

router = APIRouter(prefix="/trainers", tags=["Trainers"])

@router.post("/", response_model=TrainerResponse, status_code=status.HTTP_201_CREATED)
def create_trainer(trainer: TrainerCreate, db: Session = Depends(get_db),
                   current_user=Depends(require_role(["admin"]))):
    return TrainerService.create_trainer(db, trainer)

@router.get("/", response_model=List[TrainerResponse])
def get_trainers(db: Session = Depends(get_db),
                 current_user=Depends(require_role(["admin", "trainer", "member"]))):
    return TrainerService.get_trainers(db)

@router.put("/{trainer_id}", response_model=TrainerResponse)
def update_trainer(trainer_id: int, trainer_update: TrainerUpdate, db: Session = Depends(get_db),
                   current_user=Depends(require_role(["admin"]))):
    return TrainerService.update_trainer(db, trainer_id, trainer_update)

@router.delete("/{trainer_id}")
def delete_trainer(trainer_id: int, db: Session = Depends(get_db),
                   current_user=Depends(require_role(["admin"]))):
    return TrainerService.delete_trainer(db, trainer_id)

@router.post("/{trainer_id}/members/{member_id}")
def assign_trainer_to_member(trainer_id: int, member_id: int, db: Session = Depends(get_db),
                             current_user=Depends(require_role(["admin", "trainer"]))):
    return TrainerService.assign_trainer_to_member(db, trainer_id, member_id)

@router.get("/{trainer_id}/members", response_model=List[MemberResponse])
def get_trainer_members(trainer_id: int, db: Session = Depends(get_db),
                        current_user=Depends(require_role(["admin", "trainer", "member"]))):
    return TrainerService.get_trainer_members(db, trainer_id)