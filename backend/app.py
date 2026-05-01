import os
from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

from controllers.weather_controller import weather_bp
from controllers.news_controller import news_bp
from controllers.joke_controller import joke_bp
from controllers.recipe_controller import recipe_bp
from controllers.vehicle_controller import vehicle_bp
from controllers.stock_controller import stock_bp
from controllers.nasa_controller import nasa_bp


class AppFactory:
    def create_app(self):
        app = Flask(
            __name__,
            static_folder=os.path.join(os.path.dirname(__file__), "..", "frontend"),
            static_url_path="",
        )

        CORS(app, resources={r"/*": {"origins": "*"}})

        app.register_blueprint(weather_bp)
        app.register_blueprint(news_bp)
        app.register_blueprint(joke_bp)
        app.register_blueprint(recipe_bp)
        app.register_blueprint(vehicle_bp)
        app.register_blueprint(stock_bp)
        app.register_blueprint(nasa_bp)

        @app.route("/")
        def index():
            return app.send_static_file("index.html")

        @app.errorhandler(404)
        def handle_not_found(error):
            return jsonify({"status": "error", "data": None, "message": "Endpoint not found."}), 404

        @app.errorhandler(500)
        def handle_server_error(error):
            return jsonify({"status": "error", "data": None, "message": "Internal server error."}), 500

        return app


app = AppFactory().create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)