from sqlalchemy import text

from app.database.session import get_database


def test_index_page_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"MicroDex" in response.data


def test_sqlite_connection_works(app):
    database = get_database(app)
    engine = database["engine"]

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1")).scalar_one()

    assert result == 1


def test_main_blueprint_is_registered(app):
    assert "main" in app.blueprints
