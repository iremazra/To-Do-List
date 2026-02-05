from fastapi import FastAPI
from routes import user #register ve login endpointleri burada
from sqlalchemy.exc import OperationalError
from models import Base
from database import engine

Base.metadata.create_all(bind=engine)

app=FastAPI() #FastAPI nesnesi oluşturuyoruz.

app.include_router(user.router) #/register ve /login route'larını aktif ediyoruz.

@app.get("/")
def root():
    return {"message": "Hello World"}
