from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

# temporary in-memory user storage
users_db = {}

# request models
class RegisterUser(BaseModel):
    username: str
    password: str

class LoginUser(BaseModel):
    username: str
    password: str


@router.post("/register")
def register(user: RegisterUser):

    if user.username in users_db:
        raise HTTPException(status_code=400, detail="User already exists")

    users_db[user.username] = {
        "username": user.username,
        "password": user.password
    }

    return {"message": "User registered successfully"}


@router.post("/login")
def login(user: LoginUser):

    if user.username not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    stored_user = users_db[user.username]

    if stored_user["password"] != user.password:
        raise HTTPException(status_code=401, detail="Invalid password")

    return {
        "message": "Login successful",
        "username": user.username
    }