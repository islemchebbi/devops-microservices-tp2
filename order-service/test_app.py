
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock, MagicMock
from app import app, orders

client = TestClient(app)


def setup_function():
    orders.clear()


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "order-service"


def test_list_orders():
    response = client.get("/orders")

    assert response.status_code == 200
    assert response.json() == []


def test_create_order():
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 1,
        "name": "Laptop",
        "price": 1200.0
    }

    with patch("app.httpx.AsyncClient") as mock_client:
        mock_instance = mock_client.return_value.__aenter__.return_value
        mock_instance.get = AsyncMock(return_value=mock_response)

        response = client.post(
            "/orders",
            json={"product_id": 1, "quantity": 2}
        )

    assert response.status_code == 200
    assert response.json()["product_name"] == "Laptop"
    assert response.json()["quantity"] == 2
    assert response.json()["total"] == 2400.0


def test_product_not_found():
    mock_response = MagicMock()
    mock_response.status_code = 404

    with patch("app.httpx.AsyncClient") as mock_client:
        mock_instance = mock_client.return_value.__aenter__.return_value
        mock_instance.get = AsyncMock(return_value=mock_response)

        response = client.post(
            "/orders",
            json={"product_id": 999, "quantity": 1}
        )

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"
