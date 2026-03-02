from fastapi import FastAPI
from app.database import engine, Base
from app.models.user import User
from app.routes import auth

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Backend running successfully"}

app.include_router(auth.router)