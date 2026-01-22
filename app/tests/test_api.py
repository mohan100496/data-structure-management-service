from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_create_dataset():
    res = client.post("/datasets", json={"name": "Customer"})
    assert res.status_code == 201

def test_duplicate_element():
    client.post("/datasets", json={"name": "Order"})
    client.post("/datasets/2/elements", json={"name": "order_id", "data_type": "string"})
    res = client.post("/datasets/2/elements", json={"name": "order_id", "data_type": "string"})
    assert res.status_code == 400
