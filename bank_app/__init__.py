from flask import Flask
from .config import Config


def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    app.config.from_object(Config)

    from bank_app.routes.web import web_bp
    app.register_blueprint(web_bp)

    return app

