import os
import requests

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")


def fetch_learning_images(query="communication skills", per_page=5):

    url = "https://api.pexels.com/v1/search"

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": query,
        "per_page": per_page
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

    return images