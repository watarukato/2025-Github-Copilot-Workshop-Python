from flask import Flask

from .config import Config
from .infrastructure.in_memory_repository import InMemoryRepository
from .infrastructure.system_clock import SystemClock
from .presentation.routes import bp as presentation_bp


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    app.extensions["repository"] = InMemoryRepository()
    app.extensions["clock"] = SystemClock()

    app.register_blueprint(presentation_bp)
    return app
