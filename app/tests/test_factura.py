import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_crear_factura_stock_insuficiente():
    # 1. Crear cliente para la prueba
    cliente_resp = client.post("/clientes/", json={
        "nombre": "Ana López",
        "tipo_identificacion": "CC",
        "numero_identificacion": "987654321",
        "correo": "ana@example.com"
    })
    cliente_id = cliente_resp.json()["id"]

    # 2. Crear producto con stock = 2
    prod_resp = client.post("/productos/", json={
        "referencia": "PROD-LIMITADO",
        "nombre": "Mouse Gamer",
        "precio": 50.0,
        "stock": 2
    })
    prod_id = prod_resp.json()["id"]

    # 3. Intentar facturar cantidad = 5 (debe fallar con HTTP 400)
    factura_payload = {
        "secuencia": "FAC-0001",
        "cliente_id": cliente_id,
        "items": [
            {"producto_id": prod_id, "cantidad": 5}
        ]
    }
    response = client.post("/facturas/", json=factura_payload)
    assert response.status_code == 400
    assert "Stock insuficiente" in response.json()["detail"]