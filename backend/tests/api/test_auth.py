from fastapi.testclient import TestClient

from app.core.config import settings
from app.auth.dependencies import validate_api_key
from app.main import app


def test_invoice_routes_require_api_key():
    previous_enabled = settings.ENABLE_AUTH
    previous_key = settings.API_KEY
    settings.ENABLE_AUTH = True
    settings.API_KEY = "a" * 32
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/invoices")
            assert response.status_code == 401
            response = client.get("/api/v1/invoices", headers={"X-API-Key": "a" * 32})
            assert response.status_code != 401
    finally:
        settings.ENABLE_AUTH = previous_enabled
        settings.API_KEY = previous_key


def test_api_key_validator_rejects_missing_and_invalid_keys():
    previous_key = settings.API_KEY
    settings.API_KEY = "b" * 32
    try:
        for value in (None, "wrong"):
            try:
                validate_api_key(value)
            except Exception as exc:
                assert getattr(exc, "status_code", None) == 401
            else:
                raise AssertionError("Invalid API key was accepted")
        validate_api_key("b" * 32)
    finally:
        settings.API_KEY = previous_key
