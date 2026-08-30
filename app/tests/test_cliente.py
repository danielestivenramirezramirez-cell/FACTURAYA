import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_crear_cliente():
    payload = {
        "nombre": "Carlos Gómez",
        "tipo_identificacion": "CC",
        "numero_identificacion": "123456789",
        "telefono": "3001234567",
        "correo": "carlos@example.com"
    }
    response = client.post("/clientes/", json=payload)
    assert response.status_code == 201
    assert response.json()["numero_identificacion"] == "123456789"