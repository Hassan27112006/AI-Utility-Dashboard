from .base_service import BaseService
from config import Config


class NasaService(BaseService):
    def get_data(self):
        url = "https://api.nasa.gov/planetary/apod"
        params = {"api_key": Config.NASA_API_KEY}
        result = self.fetch(url, params=params)
        if result.get("error"):
            return result

        return {
            "title": result.get("title", "NASA Astronomy Picture of the Day"),
            "date": result.get("date", "Unknown"),
            "explanation": result.get("explanation", "No description available."),
            "media_type": result.get("media_type", "image"),
            "url": result.get("url", ""),
            "hdurl": result.get("hdurl", result.get("url", "")),
        }
