from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_jobs():
    return [
        {"title": "AI Intern"},
        {"title": "Network Engineer"},
        {"title": "Data Analyst"}
    ]