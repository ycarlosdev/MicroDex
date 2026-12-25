from flask import Flask

from app.database.session import init_database


class DatabaseExtension:
    """Extensión mínima que prepara SQLAlchemy para Flask."""

    def init_app(self, app: Flask) -> None:
        init_database(app)

        @app.teardown_appcontext
        def remove_database_session(_exception: BaseException | None = None) -> None:
            from app.database.session import get_database

            database = get_database(app)
            database["session_factory"].remove()


database = DatabaseExtension()
