import sys
from pathlib import Path

# Add the project root directory to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "Running"

def test_get_products(client):
    response = client.get("/products")
    assert response.status_code == 200
    assert len(response.json) == 4

def test_add_to_cart(client):
    response = client.post(
        "/cart",
        json={"product_id": 1, "quantity": 2}
    )

    assert response.status_code == 200
    assert response.json["total_price"] == 110000

def test_invalid_product(client):
    response = client.post(
        "/cart",
        json={"product_id": 99, "quantity": 1}
    )

    assert response.status_code == 404

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"
