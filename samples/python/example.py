"""
Simple Python example demonstrating:
- Wallet validation request formatting
- Transaction risk check request formatting
- ISO20022 message generation

This example uses only the SDK helpers (no secrets, no network calls by default).
"""

from sdk.WalletValidator import WalletValidator
from sdk.RiskChecker import RiskChecker
from sdk.ISO20022 import generate_pacs_008
from sdk.HederaMirrorNode import HederaMirrorNodeClient
from sdk.ZKVerifier import ZKVerifier
import json

def main():
    env = "sandbox"
    wallet = "0.0.12345"
    validator = WalletValidator(env=env)
    validation_req = validator.prepare_validation_request(wallet_address=wallet)
    print("Wallet Validation Request (formatted):")
    print(json.dumps(validation_req, indent=2))

    # Format a transaction risk check
    risk = RiskChecker(env=env)
    txn = {
        "amount": "1000.00",
        "currency": "USD",
        "timestamp": "2025-01-30T12:00:00Z",
        "metadata": {"purpose": "cross-border"}
    }
    risk_req = risk.prepare_transaction_risk_payload(transaction=txn, source_wallet=wallet, destination_wallet="0.0.67890")
    print("\nTransaction Risk Check Request (formatted):")
    print(json.dumps(risk_req, indent=2))

    # Generate an ISO20022 pacs.008 sample
    iso_payload = {
        "msg_id": "MSG-20250130-0001",
        "creation_datetime": "2025-01-30T12:00:00Z",
        "debtor_name": "ACME Corp",
        "debtor_account": "US123456789",
        "creditor_name": "Contoso Ltd",
        "creditor_account": "GB987654321",
        "amount": "1000.00",
        "currency": "USD"
    }
    iso_xml = generate_pacs_008(iso_payload)
    print("\nGenerated pacs.008 (sample):")
    print(iso_xml)

    # Hedera Mirror Node read-only example (no write)
    mirror = HederaMirrorNodeClient(env="testnet")
    try:
        acct_info = mirror.get_account(wallet)
        print("\nMirror Node account info (sample):")
        print(json.dumps(acct_info, indent=2))
    except Exception as e:
        print("\nMirror Node call would normally be made here; in sample context this may fail if network blocked.")
        print("Exception:", str(e))

    # Dummy ZK verification interface (simulation)
    zk = ZKVerifier(env=env)
    print("\nDummy ZK verify (simulate pass):", zk.verify_proof({"simulate": "pass"}))
    print("Dummy ZK verify (default):", zk.verify_proof({}))


if __name__ == "__main__":
    main()