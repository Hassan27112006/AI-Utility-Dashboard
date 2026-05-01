from flask import Blueprint, request
from controllers.base_controller import error_response, success_response
from services.stock_service import StockService

stock_bp = Blueprint("stock", __name__)
service = StockService()

@stock_bp.route("/stock")
def stock():
    symbol = request.args.get("symbol", "").strip()
    if not symbol:
        return error_response("Please provide a stock symbol.", 400)

    result = service.get_stock(symbol)
    if result.get("error"):
        return error_response("Unable to fetch stock data.", 502, result.get("error"))

    return success_response(result)
