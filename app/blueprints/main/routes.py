from flask import render_template

from app.blueprints.main import main_blueprint


@main_blueprint.route("/")
def index():
    return render_template("main/index.html")
