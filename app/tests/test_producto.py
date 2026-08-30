import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_crear_producto():
    payload = {
        "referencia": "PROD-001",
        "nombre": "Teclado Mecánico",
        "precio": 150.0,
        "stock": 10
    }
    response = client.post("/productos/", json=payload)
    assert response.status_code == 201
    assert response.json()["referencia"] == "PROD-001"