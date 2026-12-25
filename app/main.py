from fastapi import FastAPI
from app import models
from app.core.config import settings
from app.db.database import Base, engine

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name)

@app.get("/")
def root():
    return {"Message": "Your Movie API is running."}