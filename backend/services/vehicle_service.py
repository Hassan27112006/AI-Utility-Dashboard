from .base_service import BaseService


class VehicleService(BaseService):
    def get_vehicle(self, model):
        if not model:
            return {"error": "Vehicle model name is required."}

        url = "https://www.carqueryapi.com/api/0.3/"
        params = {"cmd": "getModels", "model": model}
        result = self.fetch(url, params=params)
        if result.get("error"):
            return result

        models = result.get("Models") or []
        if not models:
            return {"error": "No vehicle information found for that model."}

        return {
            "results": [
                {
                    "make": model_data.get("model_make_id", "Unknown"),
                    "model": model_data.get("model_name", "Unknown"),
                    "year": model_data.get("model_year", "Unknown"),
                    "trim": model_data.get("model_trim", "Standard"),
                }
                for model_data in models[:6]
            ]
        }
