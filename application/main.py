from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
from fastapi.middleware.cors import CORSMiddleware
from .routes import router
from . import database_model
from sqlalchemy.orm import session
from .database import engine,get_db


app = FastAPI()


database_model.Base.metadata.create_all(bind=engine)




'''adding cross origin resource sharing'''
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:3000 ','http://127.0.0.1:5500'],
    allow_credentials=True,
    allow_methods=['GET','PUT','POST','DELETE'],
    allow_headers=['*']
)

app.include_router(router)