from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User ,UserRole
from app.schemas import auth
from app.services.auth_service import authenticate_user, create_access_token
from app.services.member_service import MemberService
from app.schemas.member import MemberCreate

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=auth.Token)
def register(user_data: auth.UserCreate, db: Session = Depends(get_db)):
    
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    if user_data.role == "member":
        
        member_data = MemberCreate(
            name="New Member",
            age=18,
            phone="1234567890",
            email=user_data.email,
            membership_type="Basic",
            password=user_data.password
        )
        MemberService.create_member(db, member_data)
    else:
        
        from app.services.auth_service import get_password_hash
        db_user = User(
            email=user_data.email,
            password=get_password_hash(user_data.password),
            role=UserRole(user_data.role)
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
    
    access_token = create_access_token(data={"sub": user_data.email, "role": user_data.role})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=auth.Token)
def login(user_credentials: auth.UserLogin, db: Session = Depends(get_db)):
    user = authenticate_user(db, user_credentials.email, user_credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    access_token = create_access_token(data={"sub": user.email, "role": user.role.value})
    return {"access_token": access_token, "token_type": "bearer"}