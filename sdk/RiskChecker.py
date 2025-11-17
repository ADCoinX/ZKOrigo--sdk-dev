"""
RiskChecker.py

Client-side request formatting utilities for performing risk checks against the zkOrigoPlus API Gateway.
This module only prepares payloads and endpoints; it does not contact the backend or perform risk evaluation.
"""

from typing import Any, Dict


BASE_API_TEMPLATE = "https://{env}.zkorigoapi.com/v1/risk"


class RiskChecker:
    """
    Prepare risk check payloads for transactions. Integrators should send the formatted payload
    to their secure backend or directly to the API Gateway using proper authentication.
    """

    def __init__(self, env: str = "sandbox"):
        self.env = env

    def prepare_transaction_risk_payload(self, transaction: Dict[str, Any], source_wallet: str, destination_wallet: str) -> Dict[str, Any]:
        """
        Create a risk check payload for a payment/transfer.
        :param transaction: raw transaction metadata (no PII recommended)
        :param source_wallet: wallet address string
        :param destination_wallet: wallet address string
        """
        payload = {
            "source_wallet": source_wallet,
            "destination_wallet": destination_wallet,
            "amount": transaction.get("amount"),
            "currency": transaction.get("currency"),
            "timestamp": transaction.get("timestamp"),
            "metadata": transaction.get("metadata", {}),
        }
        return {"url": BASE_API_TEMPLATE.format(env=self.env), "method": "POST", "body": payload}

    def prepare_batch_risk_payload(self, transactions: list) -> Dict[str, Any]:
        """
        Prepare a batched transaction risk request.
        """
        return {"url": BASE_API_TEMPLATE.format(env=self.env) + "/batch", "method": "POST", "body": {"transactions": transactions}}