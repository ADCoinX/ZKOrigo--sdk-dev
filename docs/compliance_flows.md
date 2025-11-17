# Compliance Flows: How Banks Interpret Outputs

This document maps common validation outputs to actions a bank or payment processor might take.

Flow examples:
1) Wallet Validation
   - Output: valid/invalid with flags (kyc_pass, sanctions_hit)
   - Bank action: If kyc_pass and no sanctions_hit => proceed. If sanctions_hit => block and escalate to compliance team.

2) Transaction Risk Score
   - Output: risk_score numeric plus reasons (velocity, counterpart concentration, sanctions)
   - Bank action: risk_score > threshold => require manual review; else automated processing.

3) ISO20022 Conversion
   - Output: pacs.008/pacs.009/camt.053 XML validated to known schema
   - Bank action: ingest into payment rails or forward to clearing partners.

4) ZK Proofs (attestations)
   - Output: verified: true/false, verification metadata
   - Bank action: Accept verified proofs as cryptographic evidence for an attribute (e.g., proof of reserve) if verifier is on trust list; otherwise escalate.

Design considerations:
- Map deterministic SDK outputs to internal risk policies.
- Use append-only Hedera HCS events for an auditable trail where appropriate, but avoid placing PII on-chain.