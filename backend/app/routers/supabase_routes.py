from fastapi import APIRouter
from pydantic import BaseModel
from app.services.supabase_client import supabase

router = APIRouter()

class User(BaseModel):
    name: str
    email: str


@router.post("/users")
async def create_user(user: User):
    data = {
        "name": user.name,
        "email": user.email
    }

    result = supabase.table("users").insert(data).execute()

    return {
        "message": "User created",
        "data": result.data
    }


@router.get("/users")
async def get_users():
    result = supabase.table("users").select("*").execute()
    return result.data