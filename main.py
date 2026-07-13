from fastapi import FastAPI, Depends
from app.schemas.userSchema import UserCreate, UserLogin, UserResponse
from app.db.database import SessionLocal
from sqlalchemy.orm import Session
from app.api.routes import usersRoute

app = FastAPI()
app.include_router(usersRoute.router)
    