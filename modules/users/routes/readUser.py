from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal
from modules.users import crud
from modules.users.schema.schemas import UserResponse
from modules.users.dependencies import get_current_role

router = APIRouter()

# dependency untuk db session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# read semua user (hanya admin)
@router.get("/users/", response_model=List[UserResponse])
def read_users(role: str = Depends(get_current_role), db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    return crud.get_users(db)

# read user by id
@router.get("/users/{user_id}", response_model=UserResponse)
def read_user(user_id: int, role: str = Depends(get_current_role), db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if role == "staff" and user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return user
