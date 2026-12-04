import os

from dotenv import load_dotenv
from fastapi import FastAPI,Depends
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session, sessionmaker
from typing import Annotated

load_dotenv()



def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()
        
db_dependency = Annotated[Session, Depends(get_db)]




DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
Sessionlocal = sessionmaker(autoflush = False, autocommit = False, bind = engine)
Base = declarative_base()

