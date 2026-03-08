from fastapi import APIRouter
import requests
import os

router = APIRouter()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

@router.get("/news")
def get_market_news():

    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "category": "technology",
        "country": "us",
        "pageSize": 6,
        "apiKey": NEWS_API_KEY
    }

    try:

        response = requests.get(url, params=params)
        data = response.json()

        news = []

        for article in data.get("articles", []):

            news.append({
                "title": article.get("title"),
                "url": article.get("url"),
                "image": article.get("urlToImage")
            })

        return {"news": news}

    except Exception as e:

        return {
            "news": [],
            "error": str(e)
        }