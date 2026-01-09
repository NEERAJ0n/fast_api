from fastapi import FastAPI

from .database import engine
from . import models
from .routers import user, auth

app = FastAPI(title="My FastAPI Backend")

models.Base.metadata.create_all(bind=engine)

app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Backend is running successfully"}
