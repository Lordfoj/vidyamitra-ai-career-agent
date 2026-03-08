import os
import requests

NEWS_API_KEY = os.getenv("NEWS_API_KEY")


def fetch_market_news(query="technology"):

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": query,
        "apiKey": NEWS_API_KEY,
        "pageSize": 5,
        "sortBy": "publishedAt",
        "language": "en"
    }

    response = requests.get(url, params=params)
    data = response.json()

    news_list = []

    for article in data.get("articles", []):
        news_list.append({
            "title": article["title"],
            "source": article["source"]["name"],
            "url": article["url"],
            "published_at": article["publishedAt"]
        })

    return news_list