import os
import pytest
from fastapi.testclient import TestClient

from pokedex_api.app.main import app
from pokedex_api.app.db.database import crear_tablas

DB_PATH = "pokedex.db"


@pytest.fixture(scope="session", autouse=True)
def prepare_database():

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    crear_tablas()


@pytest.fixture
def client():
    return TestClient(app)
