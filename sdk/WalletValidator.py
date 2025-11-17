"""
WalletValidator.py

Client-side formatting utilities for wallet validation requests against the zkOrigoPlus API Gateway.
This module does not perform network operations by default; it returns a safe, testable request payload.
"""

from typing import Dict, Any

BASE_API_TEMPLATE = "https://{env}.zkorigoapi.com/v1/wallets/validate"


class WalletValidator:
    def __init__(self, env: str = "sandbox"):
        self.env = env

    def prepare_validation_request(self, wallet_address: str, standards: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Prepare a wallet validation request payload.
        :param wallet_address: Address to validate (e.g., Hedera account or token-wallet)
        :param standards: Optional standards to validate against (KYC, sanctions, token-holdings etc.)
        """
        payload = {
            "wallet_address": wallet_address,
            "standards": standards or {"kyc": True, "sanctions": True},
        }
        return {"url": BASE_API_TEMPLATE.format(env=self.env), "method": "POST", "body": payload}