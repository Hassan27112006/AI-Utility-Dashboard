import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
    NEWS_API_KEY = os.getenv("NEWS_API_KEY")
    STOCK_API_KEY = os.getenv("STOCK_API_KEY")
    NASA_API_KEY = os.getenv("NASA_API_KEY")
    RECIPE_API_KEY = os.getenv("RECIPE_API_KEY")
