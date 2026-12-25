from pathlib import Path

from flask import Flask

from app.config import Config
from app.extensions import database


def create_app(test_config: dict[str, object] | None = None) -> Flask:
    """Crea y configura una instancia de la aplicación Flask."""

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    # Flask crea esta carpeta; aquí también garantizamos su existencia.
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    database.init_app(app)

    from app.blueprints.main import main_blueprint

    app.register_blueprint(main_blueprint)

    return app
