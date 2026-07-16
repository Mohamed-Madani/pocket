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
        # Construction de l'objet User (modèle ORM)
        db_user = User(
            email = user.email,
            hashed_password = hash_password(user.password),
            first_name = user.first_name,
            last_name = user.last_name,
            phone_number = user.phone_number,
        )
        # Vérification de l'unicité de l'email
        existing_user = db.query(User).filter(User.email == db_user.email).first()
        if existing_user:
            raise HTTPException(
                status_code= status.HTTP_404_NOT_FOUND,
                detail= "Veuillez entrez un email valid"
            )
        # Insertion dans la base de données
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except SQLAlchemyError:
        # En cas d'erreur SQL (ex: violation de contrainte), on annule la transaction
        db.rollback()
        raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "Une erreur est survenue lors de la creation."    
            )

@router.get("/", response_model= list[UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    # Récupération de tous les enregistrements de la table 'users'
    users = db.query(User).all()
    return users

@router.get("/{id}", response_model= UserResponse)
def get_user(id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        # Récupération de l'utilisateur existant
        user = db.query(User).filter(User.id == id).first()
        if user is None:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Aucun utilisateur trouvé"    
            )
        return user
    except SQLAlchemyError:
        # Récupération de tous les enregistrements de la table 'users'
        db.rollback()
        raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "Une erreur est survenue lors de la recherche."    
            )
    
@router.patch("/{id}", response_model = UserResponse)
def update_user(id: uuid.UUID, user_update : UserUpdate, db: Session = Depends(get_db)):
    try:
        # Récupération de l'utilisateur existant
        user = db.query(User).filter(User.id == id).first()
        if user is None:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Aucun utilisateur trouvé"    
            )
        # Récupération des champs à mettre à jour
        # model_dump(exclude_unset=True) crée un dict contenant uniquement
        # les champs qui ont été explicitement fournis dans la requête.
        update_data = user_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)   
            
        # Sauvegarde en base
        db.commit()
        db.refresh(user)
        return user
    
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "Une erreur est survenue lors de la recherche."    
            )
        
@router.delete("/{id}")
def delete_user(id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        # Vérification de l'existence de l'utilisateur
        user = db.query(User).filter(User.id == id).first()
        if user is None:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Aucun utilisateur trouvé"    
            )
        # Suppression et validation
        db.delete(user)
        db.commit()
        return {"Message": "Utilisateur Supprimé !"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
                status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail = "Une erreur est survenue lors de la suppression de l'utilisateur."    
            )