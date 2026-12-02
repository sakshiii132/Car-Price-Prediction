
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_prediction():
    payload = {
        "year": 2019,
        "mileage": 25000,
        "tax": 150,
        "mpg": 55.4,
        "engineSize": 1.5,
        "model": "Focus",
        "transmission": "Manual",
        "fuelType": "Petrol"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200
    assert "predicted_price" in response.json()
