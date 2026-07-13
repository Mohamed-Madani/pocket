from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "postgresql://mac:@localhost:5432/pocket"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit= False,
    autoflush= False,
    bind=engine
)

class Base(DeclarativeBase):
    pass