from pydantic import BaseModel
import uuid
from datetime import datetime

class UserCreate(BaseModel):
    email: str
    password: str
    first_name: str
    last_name: str
    phone_number: str
class UserUpdate(BaseModel):
    email: str
    first_name: str
    last_name: str
    phone_number: str
    
class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: uuid.UUID
    email: str
    first_name: str
    last_name: str
    phone_number: datetime
    created_at: datetime
    updated_at: datetime