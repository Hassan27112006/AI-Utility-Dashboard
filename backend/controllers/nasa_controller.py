from flask import Blueprint
from controllers.base_controller import error_response, success_response
from services.nasa_service import NasaService

nasa_bp = Blueprint("nasa", __name__)
service = NasaService()

@nasa_bp.route("/nasa")
def nasa():
    result = service.get_data()
    if result.get("error"):
        return error_response("Unable to fetch NASA data.", 502, result.get("error"))

    return success_response(result)
