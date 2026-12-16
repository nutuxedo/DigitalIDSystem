import base64
import json
from datetime import date, timedelta

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from backend import verify_app
from backend.verify_qr import check_expiry, check_status, verify_payload


@pytest.fixture
def signing_key_pair():
    private_key = Ed25519PrivateKey.generate()
    return private_key, private_key.public_key()


def signed_payload(private_key, payload):
    message = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    signed = payload.copy()
    signed["signature"] = base64.b64encode(private_key.sign(message)).decode("ascii")
    return signed


def test_verify_payload_accepts_valid_signature(signing_key_pair):
    private_key, public_key = signing_key_pair
    payload = signed_payload(private_key, {"id": "ID-001"})

    assert verify_payload(payload, public_key)


def test_verify_payload_rejects_modified_payload(signing_key_pair):
    private_key, public_key = signing_key_pair
    payload = signed_payload(private_key, {"id": "ID-001"})
    payload["id"] = "ID-002"

    assert not verify_payload(payload, public_key)


def test_check_expiry_accepts_expiry_date():
    assert check_expiry({"expiry": date.today().isoformat()})


def test_check_expiry_rejects_expired_qr():
    yesterday = (date.today() - timedelta(days=1)).isoformat()

    assert not check_expiry({"expiry": yesterday})


def test_check_status_only_accepts_approved_ids():
    assert check_status({"status": " Approved "})
    assert not check_status({"status": "pending"})


def test_verify_endpoint_accepts_valid_qr(monkeypatch, signing_key_pair):
    private_key, public_key = signing_key_pair
    record = {
        "firstname": "Sam",
        "lastname": "Example",
        "role": "Guest",
        "bandname": "Example Band",
        "status": "approved",
    }
    qr_payload = signed_payload(
        private_key,
        {
            "id": "ID-001",
            **record,
            "event": "Example Event",
            "expiry": date.today().isoformat(),
        },
    )
    monkeypatch.setattr(verify_app, "load_public_key", lambda: public_key)
    monkeypatch.setattr(verify_app, "load_id_lists", lambda: {"ID-001": record})

    response = verify_app.verify_app.test_client().post(
        "/verify",
        json={"qr_data": json.dumps(qr_payload)},
    )

    assert response.status_code == 200
    body = response.get_json()
    assert body["accepted"]
    assert body["details"]["id"] == "ID-001"
    assert "signature" not in body["details"]


def test_verify_endpoint_rejects_invalid_request():
    response = verify_app.verify_app.test_client().post(
        "/verify",
        json={"qr_data": 123},
    )

    assert response.status_code == 400
    assert response.get_json()["message"] == "Invalid QR request."


def test_verify_endpoint_reports_live_revocation(monkeypatch, signing_key_pair):
    private_key, public_key = signing_key_pair
    record = {
        "firstname": "Sam",
        "lastname": "Example",
        "role": "Guest",
        "bandname": "Example Band",
        "status": "revoked",
    }
    qr_payload = signed_payload(
        private_key,
        {
            "id": "ID-001",
            "firstname": "Sam",
            "lastname": "Example",
            "role": "Guest",
            "bandname": "Example Band",
            "status": "approved",
            "event": "Example Event",
            "expiry": date.today().isoformat(),
        },
    )
    monkeypatch.setattr(verify_app, "load_public_key", lambda: public_key)
    monkeypatch.setattr(verify_app, "load_id_lists", lambda: {"ID-001": record})

    response = verify_app.verify_app.test_client().post(
        "/verify",
        json={"qr_data": json.dumps(qr_payload)},
    )

    assert response.status_code == 400
    assert response.get_json()["message"] == "ID has been revoked."


def test_status_endpoint_reports_sheets_unavailable(monkeypatch):
    def unavailable_registry():
        raise RuntimeError("Google Sheets is unavailable.")

    monkeypatch.setattr(verify_app, "load_id_lists", unavailable_registry)
    response = verify_app.verify_app.test_client().get("/status")

    assert response.status_code == 503
    assert response.get_json() == {"connected": False}
