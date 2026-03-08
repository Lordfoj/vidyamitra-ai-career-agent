import requests
import os

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def fetch_learning_videos(topic):

    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "key": YOUTUBE_API_KEY,
        "q": f"{topic} programming tutorial",
        "part": "snippet",
        "maxResults": 6,
        "type": "video"
    }

    response = requests.get(url, params=params)
    data = response.json()

    videos = []

    for item in data.get("items", []):

        videos.append({
            "title": item["snippet"]["title"],
            "url": f"https://youtube.com/watch?v={item['id']['videoId']}",
            "thumbnail": item["snippet"]["thumbnails"]["medium"]["url"]
        })

    return videos