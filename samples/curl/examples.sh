#!/usr/bin/env bash
# Curl examples for zkOrigoPlus developer toolkit flows.
# Replace {env} with 'sandbox' or 'production' and provide proper authentication to real endpoints.

API_BASE="https://{env}.zkorigoapi.com/v1"

# 1) AML Unified (example)
echo "AML Unified - example POST (payload displayed)"
cat <<'PAYLOAD' | sed -n '1,200p'
{
  "wallet_address": "0.0.12345",
  "checks": ["aml", "sanctions", "peps"]
}
PAYLOAD
# curl -X POST "$API_BASE/aml" -H "Content-Type: application/json" -d @-


# 2) ISO 20022 Conversion (example)
echo "ISO20022 Conversion - send a conversion request"
cat <<'PAYLOAD' | sed -n '1,200p'
{
  "input_format": "simple-json",
  "target": "pacs.008",
  "payload": {
    "msg_id": "MSG-0001",
    "debtor_name": "ACME",
    "creditor_name": "Contoso",
    "amount": "1000.00",
    "currency": "USD"
  }
}
PAYLOAD
# curl -X POST "$API_BASE/iso/convert" -H "Content-Type: application/json" -d @-


# 3) RWA Attestation
echo "RWA Attestation - request"
cat <<'PAYLOAD' | sed -n '1,200p'
{
  "asset_id": "RWA-0001",
  "owner_wallet": "0.0.12345",
  "attestation_type": "ownership"
}
PAYLOAD
# curl -X POST "$API_BASE/rwa/attest" -H "Content-Type: application/json" -d @-


# 4) ZK Proof Verification
echo "ZK Proof Verification - example"
cat <<'PAYLOAD' | sed -n '1,200p'
{
  "proof": { "type": "mock", "simulate": "pass" },
  "context": { "txn_id": "TX-1000" }
}
PAYLOAD
# curl -X POST "$API_BASE/zk/verify" -H "Content-Type: application/json" -d @-


# 5) Stateless KYC
echo "Stateless KYC - validate wallet"
cat <<'PAYLOAD' | sed -n '1,200p'
{
  "wallet_address": "0.0.12345",
  "kyc_level": "basic"
}
PAYLOAD
# curl -X POST "$API_BASE/wallets/validate" -H "Content-Type: application/json" -d @-


# 6) Cross-Border Payment Validation
echo "Cross-Border Payment Validation - example"
cat <<'PAYLOAD' | sed -n '1,200p'
{
  "transaction": {
    "amount": "1000.00",
    "currency": "USD",
    "source": "0.0.12345",
    "destination": "0.0.67890"
  },
  "checks": ["sanctions", "aml", "risk_score"]
}
PAYLOAD
# curl -X POST "$API_BASE/risk" -H "Content-Type: application/json" -d @-