from .base_service import BaseService


class JokeService(BaseService):
    def get_joke(self):
        result = self.fetch("https://official-joke-api.appspot.com/random_joke")
        if result.get("error"):
            return result

        return {
            "setup": result.get("setup", "No setup available."),
            "punchline": result.get("punchline", "No punchline available."),
        }
