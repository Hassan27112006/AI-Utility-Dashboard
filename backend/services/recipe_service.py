from .base_service import BaseService
from config import Config


class RecipeService(BaseService):
    def get_recipe(self, dish):
        if not dish:
            return {"error": "Dish name is required to search recipes."}

        if Config.RECIPE_API_KEY:
            url = "https://api.spoonacular.com/recipes/complexSearch"
            params = {"query": dish, "number": 5, "apiKey": Config.RECIPE_API_KEY}
            result = self.fetch(url, params=params)
            if result.get("error"):
                return result
            meals = result.get("results", [])
            if not meals:
                return {"error": "No recipes found for this dish."}
            return {
                "recipes": [
                    {
                        "title": meal.get("title", "No title"),
                        "id": meal.get("id"),
                        "image": meal.get("image", ""),
                    }
                    for meal in meals[:5]
                ]
            }

        url = "https://www.themealdb.com/api/json/v1/1/search.php"
        params = {"s": dish}
        result = self.fetch(url, params=params)
        if result.get("error"):
            return result

        meals = result.get("meals")
        if not meals:
            return {"error": "No recipes found for this dish."}

        return {
            "recipes": [
                {
                    "title": meal.get("strMeal", "No title"),
                    "category": meal.get("strCategory", "Unknown"),
                    "area": meal.get("strArea", "Unknown"),
                    "instructions": meal.get("strInstructions", "No instructions."),
                    "image": meal.get("strMealThumb", ""),
                    "source": meal.get("strSource") or "https://www.themealdb.com",
                }
                for meal in meals[:5]
            ]
        }
