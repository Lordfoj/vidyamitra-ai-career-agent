import os
import requests
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

def search_learning_resources(topic: str):

    url = "https://www.googleapis.com/customsearch/v1"

    params = {
        "q": topic + " programming tutorial",
        "key": GOOGLE_API_KEY,
        "cx": "YOUR_SEARCH_ENGINE_ID"
    }

    response = requests.get(url, params=params)
    data = response.json()

    results = []

    for item in data.get("items", []):
        results.append({
            "title": item["title"],
            "link": item["link"],
            "snippet": item["snippet"]
        })

    return results