from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
import uuid

from app.utils.dependencies import get_db
from app.schemas.userSchema import UserCreate, UserUpdate, UserResponse
from app.services.user_service import UserService


router = APIRouter(prefix="/users", tags=["users"])


def get_user_service(
    db: Session = Depends(get_db)
) -> UserService:
    return UserService(db)


@router.post("/", response_model=UserResponse)
def create_user(
    user: UserCreate,
    service: UserService = Depends(get_user_service)
):
    try:
        return service.create_user(user)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Une erreur est survenue lors de la création."
        )


@router.get("/", response_model=list[UserResponse])
def get_all_users(
    service: UserService = Depends(get_user_service)
):
    return service.get_all_users()


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: uuid.UUID,
    service: UserService = Depends(get_user_service)
):
    try:
        return service.get_user(user_id)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Une erreur est survenue lors de la recherche."
        )


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: uuid.UUID,
    user_update: UserUpdate,
    service: UserService = Depends(get_user_service)
):
    try:
        return service.update_user(user_id, user_update)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Une erreur est survenue lors de la modification."
        )


@router.delete("/{user_id}")
def delete_user(
    user_id: uuid.UUID,
    service: UserService = Depends(get_user_service)
):
    try:
        service.delete_user(user_id)

        return {
            "message": "Utilisateur supprimé avec succès."
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Une erreur est survenue lors de la suppression."
        )