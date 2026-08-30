import pytest
from fastapi.testclient import TestClient
from main import app
from app.config.database import Base, engine

@pytest.fixture(autouse=True)
def setup_db():
    # Limpia y recrea las tablas antes de cada test
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    return TestClient(app)