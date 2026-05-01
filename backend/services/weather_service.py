from .base_service import BaseService
from config import Config


class WeatherService(BaseService):
    def get_weather(self, city):
        if not city:
            return {"error": "City name is required."}

        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": Config.WEATHER_API_KEY,
            "units": "metric",
        }
        result = self.fetch(url, params=params)
        if result.get("error"):
            return result

        weather = result.get("weather", [{}])[0]
        main = result.get("main", {})
        wind = result.get("wind", {})

        return {
            "location": f"{result.get('name', 'Unknown')}, {result.get('sys', {}).get('country', '')}".strip(", "),
            "condition": weather.get("description", "Unknown").title(),
            "temperature": f"{round(main.get('temp', 0))}°C",
            "feels_like": f"{round(main.get('feels_like', 0))}°C",
            "humidity": f"{main.get('humidity', 0)}%",
            "wind_speed": f"{wind.get('speed', 0)} m/s",
        }
