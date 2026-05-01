from flask import Blueprint, request
from controllers.base_controller import error_response, success_response
from services.recipe_service import RecipeService

recipe_bp = Blueprint("recipe", __name__)
service = RecipeService()

@recipe_bp.route("/recipe")
def recipe():
    dish = request.args.get("dish", "").strip()
    if not dish:
        return error_response("Please enter a dish name to search recipes.", 400)

    result = service.get_recipe(dish)
    if result.get("error"):
        return error_response("Unable to fetch recipes.", 502, result.get("error"))

    return success_response(result)
