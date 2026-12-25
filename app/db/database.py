from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings

args = {}
if settings.database_url.startswith("sqlite"):
    args = {"check_same_thread": False}

engine = create_engine(settings.database_url, connect_args=args)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    with SessionLocal() as db:
        yield db