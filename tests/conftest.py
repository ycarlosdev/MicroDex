import pytest

from app import create_app


@pytest.fixture()
def app():
    test_app = create_app(
        {
            "TESTING": True,
            "DATABASE_URL": "sqlite:///:memory:",
            "SQLALCHEMY_ECHO": False,
        }
    )

    yield test_app


@pytest.fixture()
def client(app):
    return app.test_client()
