from random import randint

from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class User(BaseModel):
    username : str
    email: str
    password: str
class Public(BaseModel):
    ID : int
    username : str
    email : str
@app.post("/user", response_model=Public)
def register(user: User):
    ID = randint(1,10)
    return{
        "ID" : ID,
        "username": user.username ,
        "email": user.email ,
        "password": f"hashed_{user.password}"
    }