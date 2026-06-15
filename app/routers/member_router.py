from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.member import MemberCreate, MemberUpdate, MemberResponse
from app.services.member_service import MemberService
from app.middleware.auth import require_role

router = APIRouter(prefix="/members", tags=["Members"])

@router.post("/", response_model=MemberResponse, status_code=status.HTTP_201_CREATED)
def create_member(member: MemberCreate, db: Session = Depends(get_db),
                  current_user=Depends(require_role(["admin", "trainer"]))):
    return MemberService.create_member(db, member)

@router.get("/", response_model=List[MemberResponse])
def get_members(skip: int = 0, limit: int = 100, db: Session = Depends(get_db),
                current_user=Depends(require_role(["admin", "trainer", "member"]))):
    return MemberService.get_members(db, skip, limit)

@router.get("/{member_id}", response_model=MemberResponse)
def get_member(member_id: int, db: Session = Depends(get_db),
               current_user=Depends(require_role(["admin", "trainer", "member"]))):
    return MemberService.get_member(db, member_id)

@router.put("/{member_id}", response_model=MemberResponse)
def update_member(member_id: int, member_update: MemberUpdate, db: Session = Depends(get_db),
                  current_user=Depends(require_role(["admin", "trainer"]))):
    return MemberService.update_member(db, member_id, member_update)

@router.delete("/{member_id}")
def delete_member(member_id: int, db: Session = Depends(get_db),
                  current_user=Depends(require_role(["admin"]))):
    return MemberService.delete_member(db, member_id)