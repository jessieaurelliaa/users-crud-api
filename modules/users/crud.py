from sqlalchemy.orm import Session
from modules.users.models import User
from modules.users.schema.schemas import UserCreate, UserUpdate
from passlib.context import CryptContext

# buat password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    # truncate jika lebih dari 72 karakter
    password = password[:72]
    return pwd_context.hash(password)

# CREATE
def create_user(db: Session, user: UserCreate):
    db_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# READ by id
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

# READ by username
def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

# READ all
def get_users(db: Session):
    return db.query(User).all()

# UPDATE
def update_user(db: Session, user_id: int, user: UserUpdate):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None
    db_user.username = user.username
    db_user.email = user.email
    db_user.role = user.role
    if user.password:
        db_user.password = hash_password(user.password)
    db.commit()
    db.refresh(db_user)
    return db_user

# DELETE
def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        return None
    db.delete(db_user)
    db.commit()
    return db_user
