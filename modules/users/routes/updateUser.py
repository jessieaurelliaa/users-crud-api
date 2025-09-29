from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from modules.users import crud
from modules.users.schema.schemas import UserUpdate, UserResponse
from modules.users.dependencies import get_current_role

router = APIRouter()

# dependency untuk db session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# update user (hanya admin)
@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate, role: str = Depends(get_current_role), db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    db_user = crud.update_user(db, user_id, user)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
