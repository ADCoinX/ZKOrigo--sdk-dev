# Stateless Model Principles

This repository and the zkOrigoPlus approach are built around stateless deterministic validation. Key principles:

- No persisted PII: The validation layer should avoid storing raw PII. If needed, store deterministic hashes with appropriate salt and access controls.
- Deterministic logic: Validation results must be reproducible given the same inputs. Avoid randomness without documented seeds.
- No embedded secrets: SDK and public repositories should never include private keys, service credentials, or ARNs.
- Auditability: Record minimal audit artifacts (hashes, validation codes) enabling reproducible compliance evidence without exposing sensitive data.
- Separation of concerns: Client-side SDK prepares and formats requests. Backend services perform authorized operations (e.g., HCS publish, ZK verification).