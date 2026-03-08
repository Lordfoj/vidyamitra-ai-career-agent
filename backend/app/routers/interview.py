from fastapi import APIRouter
from app.services.interview_service import get_interview_questions

router = APIRouter()


@router.get("/{role}")
def interview(role: str):

    return get_interview_questions(role)