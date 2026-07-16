from sqlalchemy.orm import Session
from app.schemas.userSchema import UserCreate, UserUpdate
from app.utils.security import hash_password
from app.models.userModel import User
import uuid

class UserService:
    def __init__ (self, db : Session):
        self.db = db
        
    def create_user(self, user: UserCreate) -> User:
        # Vérification de l'unicité de l'email
        existing_user = self.db.query(User).filter(User.email == user.email).first()
        if existing_user:
            raise ValueError("Email already exists.")
        # Hashage du password
        hashed_password = hash_password(user.password)
        # Construction de l'objet User (modèle ORM)       
        db_user = User(
            email = user.email,
            hashed_password = hashed_password,
            first_name = user.first_name,
            last_name = user.last_name,
            phone_number = user.phone_number,
        )
        # Insertion dans la base de données
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def get_all_users(self) -> list[User]:
        users = self.db.query(User).all()
        return users
    
    def delete_user(self, id: uuid.UUID) -> None:
        user = self.get_user(id)
        self.db.delete(user)
        self.db.commit()
        return {"Message": f"User {id} deleted"}
    
    def update_user(self, id: uuid.UUID, user_update: UserUpdate):
        user = self.get_user(id)
        update_data = user_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
            
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def get_user(self, id: uuid.UUID) -> User | None:
        user = self.db.query(User).filter(User.id == id).first()
        if user is None:
            raise ValueError("User not find") 
        return user
    
