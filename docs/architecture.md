# zkOrigoPlus Architecture (High-level)

This document describes a high-level architecture for integrating zkOrigoPlus with cloud infrastructure (example AWS) and Hedera services. This is a reference architecture for developers and integrators.

Key components:
- API Gateway (Public): Accepts developer requests (wallet validation, risk checks, ISO conversion). All endpoints use secure authentication (OAuth2 or mutual TLS) in production.
- Stateless Validation Layer (Compute / FaaS): Stateless services perform deterministic validation logic. No PII or secrets are persisted. These services can be implemented as serverless functions (AWS Lambda) or containerized microservices.
- Hedera Integration:
  - Mirror Node: Used as read-only source of truth for ledger state. SDK samples use Hedera mirror node endpoints for account and transaction reads.
  - HCS (Hedera Consensus Service): Used for append-only structured compliance event publication. Actual HCS publishing requires operator keys (never present in this repo).
- Storage / Audit:
  - Minimal audit logs that store hashing of inputs and validation outputs (no raw PII), in immutable stores where required by policy.
- Observability:
  - Tracing and metrics shipped to a secure observability pipeline.
- Security:
  - Secrets and signing keys live in a managed secrets store (AWS Secrets Manager / KMS).
  - Use environment-specific endpoints and rate limiting.

Note: This repository only contains developer-facing client code and integration patterns. It does not include backend, secret or key material, or production-grade deployment scripts.