from flask import Blueprint, request
from controllers.base_controller import error_response, success_response
from services.vehicle_service import VehicleService

vehicle_bp = Blueprint("vehicle", __name__)
service = VehicleService()

@vehicle_bp.route("/vehicle")
def vehicle():
    model = request.args.get("model", "").strip()
    if not model:
        return error_response("Please provide a vehicle model to search.", 400)

    result = service.get_vehicle(model)
    if result.get("error"):
        return error_response("Unable to fetch vehicle data.", 502, result.get("error"))

    return success_response(result)
