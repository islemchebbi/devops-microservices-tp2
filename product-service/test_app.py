from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_products():
    response = client.get("/products")

    assert response.status_code == 200

    products = response.json()
    assert len(products) == 3
    assert products[0]["name"] == "Laptop"
    assert products[0]["price"] == 1200.0
