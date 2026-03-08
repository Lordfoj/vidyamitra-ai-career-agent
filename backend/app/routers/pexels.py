import os
import requests
from fastapi import APIRouter

router = APIRouter()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

@router.get("/images")
def get_learning_images(query: str = "communication skills"):

    url = "https://api.pexels.com/v1/search"

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": query,
        "per_page": 5
    }

    response = requests.get(url, headers=headers, params=params)

    data = response.json()

    images = []

    for photo in data.get("photos", []):
        images.append({
            "id": photo["id"],
            "photographer": photo["photographer"],
            "image_url": photo["src"]["medium"]
        })

    return {
        "query": query,
        "results": images
    }