from fastapi import APIRouter
from app.services.progress_service import get_user_progress

router = APIRouter()


@router.get("/{user_id}")
def progress(user_id: str):

    return get_user_progress(user_id)