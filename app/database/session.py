from collections.abc import Iterator
from contextlib import contextmanager

from flask import Flask
from sqlalchemy import Engine, create_engine, text
from sqlalchemy.orm import Session, scoped_session, sessionmaker


DATABASE_EXTENSION_KEY = "microdex_database"


def init_database(app: Flask) -> tuple[Engine, scoped_session[Session]]:
    """Crea el motor y el SessionFactory asociados a una aplicación Flask."""

    database_url = app.config["DATABASE_URL"]
    engine_options: dict[str, object] = {
        "echo": app.config.get("SQLALCHEMY_ECHO", False),
    }

    if database_url.startswith("sqlite"):
        engine_options["connect_args"] = {"check_same_thread": False}

    engine = create_engine(database_url, **engine_options)
    session_factory = scoped_session(
        sessionmaker(
            bind=engine,
            class_=Session,
            autoflush=False,
            expire_on_commit=False,
        )
    )

    app.extensions[DATABASE_EXTENSION_KEY] = {
        "engine": engine,
        "session_factory": session_factory,
    }

    # Fuerza la conexión real al arrancar; si falla, Flask muestra el error.
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return engine, session_factory


def get_database(app: Flask) -> dict[str, object]:
    """Devuelve el motor y la sesión registrados en la aplicación."""

    return app.extensions[DATABASE_EXTENSION_KEY]


@contextmanager
def database_session(app: Flask) -> Iterator[Session]:
    """Context manager sencillo para usar sesiones fuera de un request."""

    session_factory = get_database(app)["session_factory"]
    session = session_factory()

    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def close_database(app: Flask) -> None:
    """Libera la sesión scoped y desconecta el motor al finalizar la app."""

    database = app.extensions.get(DATABASE_EXTENSION_KEY)
    if not database:
        return

    database["session_factory"].remove()
    database["engine"].dispose()
