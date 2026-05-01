from .base_service import BaseService
from config import Config


class NewsService(BaseService):
    def get_news(self):
        url = "https://newsapi.org/v2/top-headlines"
        params = {
            "country": "us",
            "pageSize": 6,
            "apiKey": Config.NEWS_API_KEY,
        }
        result = self.fetch(url, params=params)
        if result.get("error"):
            return result

        articles = result.get("articles", [])
        if not articles:
            return {"error": "No news articles were returned."}

        return {
            "headlines": [
                {
                    "title": article.get("title", "Untitled"),
                    "source": article.get("source", {}).get("name", "Unknown"),
                    "summary": article.get("description", "No summary available."),
                    "url": article.get("url", ""),
                }
                for article in articles
            ]
        }
