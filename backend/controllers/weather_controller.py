from flask import Blueprint, request
from controllers.base_controller import error_response, success_response
from services.weather_service import WeatherService

weather_bp = Blueprint("weather", __name__)
service = WeatherService()

@weather_bp.route("/weather")
def weather():
    city = request.args.get("city", "").strip()
    if not city:
        return error_response("Please provide a city name." , 400)

    result = service.get_weather(city)
    if result.get("error"):
        return error_response("Unable to fetch weather data.", 502, result.get("error"))

    return success_response(result)
