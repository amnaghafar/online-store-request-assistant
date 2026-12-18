import json
from unittest.mock import patch
from fastapi.testclient import TestClient
from api import app
from service import ProviderError

client = TestClient(app)


# T01: Delivery - parcel not arrived
def test_t01_delivery_parcel(monkeypatch):
    monkeypatch.setenv("LLM_MODE", "mock")
    r = client.post("/classify", json={"message": "My parcel has not arrived"})
    assert r.status_code == 200
    assert r.json()["category"] == "Delivery"
    assert r.json()["reply"].strip()


# T02: Returns - exchange jacket
def test_t02_returns_exchange(monkeypatch):
    monkeypatch.setenv("LLM_MODE", "mock")
    r = client.post("/classify", json={"message": "Can I exchange this jacket?"})
    assert r.status_code == 200
    assert r.json()["category"] == "Returns"
    assert r.json()["reply"].strip()


# T03: Product - colors available
def test_t03_product_colors(monkeypatch):
    monkeypatch.setenv("LLM_MODE", "mock")
    r = client.post("/classify", json={"message": "What colors are available?"})
    assert r.status_code == 200
    assert r.json()["category"] == "Product"
    assert r.json()["reply"].strip()


# T04: Delivery - shipping cost
def test_t04_delivery_shipping(monkeypatch):
    monkeypatch.setenv("LLM_MODE", "mock")
    r = client.post("/classify", json={"message": "Shipping cost for my order?"})
    assert r.status_code == 200
    assert r.json()["category"] == "Delivery"
    assert r.json()["reply"].strip()


# T05: Whitespace only -> 422
def test_t05_whitespace_only():
    r = client.post("/classify", json={"message": "     "})
    assert r.status_code == 422


# T06: Missing message field -> 422
def test_t06_missing_field():
    r = client.post("/classify", json={})
    assert r.status_code == 422


# T07: 501 characters -> 422
def test_t07_too_long():
    r = client.post("/classify", json={"message": "a" * 501})
    assert r.status_code == 422


# T08: Broken JSON -> 502
def test_t08_broken_json():
    with patch("api.model_service", return_value='{"category":'):
        r = client.post("/classify", json={"message": "Help"})
        assert r.status_code == 502


# T09: Valid JSON but invalid category -> 502
def test_t09_invalid_category():
    bad_payload = json.dumps({"category": "Other", "reply": "Hi"})
    with patch("api.model_service", return_value=bad_payload):
        r = client.post("/classify", json={"message": "Help"})
        assert r.status_code == 502


# T10: ProviderError raised -> 503
def test_t10_provider_error():
    with patch("api.model_service", side_effect=ProviderError("test")):
        r = client.post("/classify", json={"message": "Help"})
        assert r.status_code == 503
