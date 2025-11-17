# Hedera Integration (Mirror Node + HCS)

This document explains how developers can use Hedera for read-only data and for append-only compliance events.

Mirror Node (Read-only):
- Purpose: Query account balances, transactions, and network state.
- Public testnet and mainnet endpoints:
  - Testnet: https://testnet.mirrornode.hedera.com/api/v1
  - Mainnet: https://mainnet-public.mirrornode.hedera.com/api/v1
- Use cases: Resolve historical transaction status, confirm token holdings, and inspect account activity for risk evaluation.
- SDK: See sdk/HederaMirrorNode.py for a minimal, read-only wrapper.

Hedera Consensus Service (HCS):
- Purpose: Append-only, timestamped publication of compliance events.
- Important: HCS publishes require operator keys and should only be done by trusted backend services.
- This repo contains sdk/HederaHCSLogger.py which formats structured events for HCS publication; it does not hold keys nor publish.
- Best practice: Format events on the client or in middleware, then forward to a secure, key-holding backend that signs and publishes to HCS.

Security and Privacy:
- Minimize PII in messages stored on Hedera. If PII is required, store only hashed references and keep mapping in secure data stores.
- Follow organizational policy for data retention and GDPR compliance.