from fastapi import FastAPI, HTTPException
from backend.auth import hash_password, verify_password, create_token
from pydantic import BaseModel
from fastapi import Depends, HTTPException
from jose import jwt, JWTError

app = FastAPI()

# JWT settings
SECRET_KEY = "secret-key"
ALGORITHM = "HS256"

fake_db = {}

@app.get("/")
def home():
    return { "Secure Music API Running"}

class UserRegister(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

@app.post("/register")
def register(user: UserRegister):
    fake_db[user.username] = hash_password(user.password)
    return {"msg": "user created"}

@app.post("/login")
def login(user: UserLogin):
    stored_user = fake_db.get(user.username)

    if not stored_user or not verify_password(user.password, stored_user):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({"sub": user.username})
    return {"access_token": token}