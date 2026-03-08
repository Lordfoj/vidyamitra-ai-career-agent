from fastapi import APIRouter
from app.services.youtube_service import fetch_learning_videos

router = APIRouter()

@router.get("/videos")
def get_videos(topic: str):

    videos = fetch_learning_videos(topic)

    return videos