from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.utils.dependancies import get_db
from app.utils.security import hash_password
from app.schemas.userSchema import UserCreate, UserLogin, UserResponse
from app.models.userModel import User
from sqlalchemy.exc import SQLAlchemyError

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model= UserResponse)
def create_user(user : UserCreate, db: Session = Depends(get_db)):
    try:
        db_user = User(
            email = user.email,
            hashed_password = hash_password(user.password),
            first_name = user.first_name,
            last_name = user.last_name,
            phone_number = user.phone_number,
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except SQLAlchemyError:
        db.rollback()
        raise 

"""
@router.get("/")
def get_all_users(db: Session = Depends(get_db)):
    pass

@router.get("/{user_id}")
def get_user(user_id: str, db: Session):
    pass


@router.put("/{user_id}")
def update_user(user_id: str, db: Session):
    pass

@router.delete("/{user_id}")
def delete_user(user_id: str, db: Session):
    pass
"""