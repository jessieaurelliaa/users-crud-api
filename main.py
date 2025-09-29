from fastapi import FastAPI
from database import Base, engine
from modules.users.models import User
from modules.users.routes import createUser, readUser, updateUser, deleteUser

# buat tabel di database kalau belum ada
Base.metadata.create_all(bind=engine)

app = FastAPI()

# include routes
app.include_router(createUser.router)
app.include_router(readUser.router)
app.include_router(updateUser.router)
app.include_router(deleteUser.router)

@app.get("/")
def read_root():
    return {"message": "Users API is running!"}
