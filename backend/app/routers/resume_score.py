from fastapi import APIRouter
from pydantic import BaseModel
from app.services.resume_service import add_resume_score, get_resume_scores

router = APIRouter()

class ResumeScore(BaseModel):
    user_id: str
    score: int
    feedback: str


@router.post("/add")
def create_resume_score(data: ResumeScore):
    return add_resume_score(data.dict())


@router.get("/{user_id}")
def fetch_scores(user_id: str):
    return get_resume_scores(user_id)