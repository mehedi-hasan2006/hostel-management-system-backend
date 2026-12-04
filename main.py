from fastapi import FastAPI

from database import engine
from models import Base
from router import admin, auth, student

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(student.router)
app.include_router(admin.router)