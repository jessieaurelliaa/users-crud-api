from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr, constr, validator
from sqlalchemy.orm import Session
from modules.users.models import User
from modules.users.crud import get_user_by_username, create_user
from database import get_db
import re
from datetime import datetime
from passlib.context import CryptContext

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Schema request
class UserCreate(BaseModel):
    username: constr(min_length=6, max_length=15, pattern="^[a-z0-9]+$")
    email: EmailStr
    password: constr(min_length=8, max_length=20)
    role: constr(pattern="^(admin|staff)$")

    @validator('password')
    def password_complexity(cls, v):
        if not re.search(r'[A-Z]', v):
            raise ValueError('Password harus memiliki minimal 1 huruf kapital')
        if not re.search(r'[a-z]', v):
            raise ValueError('Password harus memiliki minimal 1 huruf kecil')
        if not re.search(r'\d', v):
            raise ValueError('Password harus memiliki minimal 1 angka')
        if not re.search(r'[!@]', v):
            raise ValueError('Password harus memiliki minimal 1 karakter khusus (! atau @)')
        return v

# Endpoint create user
@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)):
    if get_user_by_username(db, user.username):
        raise HTTPException(status_code=400, detail="Username sudah digunakan")

    hashed_password = pwd_context.hash(user.password[:72])  # ✅ aman
    user_data = User(
        username=user.username,
        email=user.email,
        password=hashed_password,
        role=user.role,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )

    created_user = create_user(db, user_data)  # ⬅️ ini manggil dari crud.py
    return {
        "id": created_user.id,
        "username": created_user.username,
        "email": created_user.email,
        "role": created_user.role,
        "created_at": created_user.created_at,
        "updated_at": created_user.updated_at
    }

