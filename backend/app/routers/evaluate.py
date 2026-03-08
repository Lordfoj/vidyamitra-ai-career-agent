from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def evaluate():
    return {"message": "Skill evaluation endpoint"}