from flask import Blueprint
from controllers.base_controller import error_response, success_response
from services.news_service import NewsService

news_bp = Blueprint("news", __name__)
service = NewsService()

@news_bp.route("/news")
def news():
    result = service.get_news()
    if result.get("error"):
        return error_response("Unable to load news articles.", 502, result.get("error"))

    return success_response(result)
