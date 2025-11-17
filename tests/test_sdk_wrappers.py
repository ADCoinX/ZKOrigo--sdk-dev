"""
Mock tests for SDK wrapper formatting functions.
These tests avoid network access and validate payload construction and dummy interfaces.
"""

import pytest
from sdk.WalletValidator import WalletValidator
from sdk.RiskChecker import RiskChecker
from sdk.ZKVerifier import ZKVerifier
from sdk.ISO20022 import generate_pacs_008

def test_wallet_validator_format():
    v = WalletValidator(env="sandbox")
    req = v.prepare_validation_request("0.0.123", {"kyc": True})
    assert req["method"] == "POST"
    assert "wallet_address" in req["body"]
    assert req["body"]["wallet_address"] == "0.0.123"
    assert "sandbox" in req["url"]

def test_risk_checker_format():
    r = RiskChecker(env="sandbox")
    txn = {"amount": "10.00", "currency": "USD", "timestamp": "2025-01-30T12:00:00Z"}
    formatted = r.prepare_transaction_risk_payload(txn, "0.0.1", "0.0.2")
    assert formatted["method"] == "POST"
    assert formatted["body"]["amount"] == "10.00"
    assert formatted["url"].startswith("https://")

def test_zk_verifier_dummy():
    z = ZKVerifier(env="sandbox")
    pass_res = z.verify_proof({"simulate": "pass"})
    fail_res = z.verify_proof({})
    assert pass_res["verified"] is True
    assert fail_res["verified"] is False

def test_iso_generator():
    payload = {
        "msg_id": "MSG-1",
        "creation_datetime": "2025-01-30T12:00:00Z",
        "debtor_name": "A",
        "debtor_account": "ACC1",
        "creditor_name": "B",
        "creditor_account": "ACC2",
        "amount": "100",
        "currency": "USD"
    }
    xml = generate_pacs_008(payload)
    assert "<Document>" in xml
    assert "pacs.008" not required; template is lightweight for testing