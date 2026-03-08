from fastapi import APIRouter
from pydantic import BaseModel
from app.services.skills_service import add_skill, get_user_skills

router = APIRouter()


class Skill(BaseModel):
    user_id: str
    skill_name: str
    level: str


@router.post("/add")
def add(skill: Skill):

    return add_skill(skill.dict())


@router.get("/{user_id}")
def get(user_id: str):

    return get_user_skills(user_id)