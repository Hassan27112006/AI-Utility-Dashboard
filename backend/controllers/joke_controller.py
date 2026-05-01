from flask import Blueprint
from controllers.base_controller import error_response, success_response
from services.joke_service import JokeService

joke_bp = Blueprint("joke", __name__)
service = JokeService()

@joke_bp.route("/joke")
def joke():
    result = service.get_joke()
    if result.get("error"):
        return error_response("Unable to load a joke right now.", 502, result.get("error"))

    return success_response(result)
