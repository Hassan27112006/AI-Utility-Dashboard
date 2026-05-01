from .base_service import BaseService
from config import Config


class StockService(BaseService):
    def get_stock(self, symbol):
        if not symbol:
            return {"error": "Stock symbol is required."}

        url = "https://www.alphavantage.co/query"
        params = {
            "function": "GLOBAL_QUOTE",
            "symbol": symbol,
            "apikey": Config.STOCK_API_KEY,
        }
        result = self.fetch(url, params=params)
        if result.get("error"):
            return result

        quote = result.get("Global Quote") or {}
        if not quote:
            detail = result.get("Note") or result.get("Error Message") or "No stock data returned."
            return {"error": detail}

        return {
            "symbol": quote.get("01. symbol", symbol.upper()),
            "price": quote.get("05. price", "N/A"),
            "change": quote.get("09. change", "N/A"),
            "change_percent": quote.get("10. change percent", "N/A"),
            "volume": quote.get("06. volume", "N/A"),
        }
