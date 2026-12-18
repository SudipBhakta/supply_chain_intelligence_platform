from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declerative_base

from app.config import settings

engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(bind=engine,autoflush = false)

class Base(declerative_base):
    pass

def get_db():
    with SessionLocal() as db:
        yield db

