from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.utils.dependancies import get_db
from app.utils.security import hash_password
from app.schemas.userSchema import UserCreate, UserUpdate, UserResponse
from app.models.userModel import User
from sqlalchemy.exc import SQLAlchemyError
import uuid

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
        raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "Une erreur est survenue lors de la creation."    
            )

@router.get("/", response_model= list[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users

@router.get("/{id}", response_model= UserResponse)
def get_user(id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.id == id).first()
        if user is None:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Aucun utilisateur trouvé"    
            )
        return user
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "Une erreur est survenue lors de la recherche."    
            )
    
"""
@router.patch("/{id}")
def update_user(id: uuid.UUID, user : UserUpdate, db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.id == id).first()
        if user is None:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Aucun utilisateur trouvé"    
            )
        else:
            user_update = User(
                first_name = user.first_name,
                last_name = user.last_name,
                email = user.email,
                phone_number = user.phone_number
            )
            db.add(user_update)
            db.commit()
            db.refresh(user_update)
            return user_update
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "Une erreur est survenue lors de la recherche."    
            )

@router.delete("/{user_id}")
def delete_user(user_id: str, db: Session):
    pass
"""