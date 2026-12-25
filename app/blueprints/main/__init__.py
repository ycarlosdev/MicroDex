from flask import Blueprint


main_blueprint = Blueprint(
    "main",
    __name__,
    template_folder="templates",
    static_folder='static'
)

from app.blueprints.main import routes  # noqa: E402, F401
