from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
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

# delete user (hanya admin)
@router.delete("/users/{user_id}", response_model=UserResponse)
def delete_user(user_id: int, role: str = Depends(get_current_role), db: Session = Depends(get_db)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    db_user = crud.delete_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
