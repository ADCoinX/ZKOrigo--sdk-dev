# API Usage (Sandbox & Production)

This document describes how client integrations should format and call the zkOrigoPlus API Gateway.

Base URL template:
  https://{env}.zkorigoapi.com

Replace {env} with:
- sandbox (for integration and dev)
- production (for live systems)

Common endpoints (examples):
- Wallet validation (POST): /v1/wallets/validate
- Risk checks (POST): /v1/risk
- ISO conversion (POST): /v1/iso/convert
- ZK verify (POST): /v1/zk/verify

Authentication:
- Sandbox: may allow API-key or bearer tokens for testing.
- Production: use OAuth 2.0 or mTLS as per your enterprise policies.

Client-side responsibilities:
- Sanitize and normalize inputs (do not include raw PII if avoidable).
- Use SDK helpers to format JSON payloads and ISO XML templates.
- Forward formatted payloads to secure backend or the API Gateway configured with auth.

Example request shape (wallet validation):
POST https://{env}.zkorigoapi.com/v1/wallets/validate
{
  "wallet_address": "0.0.12345",
  "standards": {"kyc": true, "sanctions": true}
}

Responses:
- The API returns structured JSON with status codes and a deterministic result object suitable for downstream consumption by banks or payment processors.