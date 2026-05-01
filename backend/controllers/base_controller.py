from flask import jsonify


def success_response(data, message=""):
    return jsonify({
        "status": "success",
        "data": data,
        "message": message,
    }), 200


def error_response(message, status_code=400, details=None):
    payload = {
        "status": "error",
        "data": None,
        "message": message,
    }
    if details:
        payload["details"] = details
    return jsonify(payload), status_code
