"""
HederaMirrorNode.py

Read-only wrapper interfaces to query Hedera Mirror Node REST API.
This module performs only read-only HTTP requests (GET) and is safe for
developer-facing samples. It does not contain private keys nor write
capabilities to Hedera Consensus Service (HCS).
"""

from typing import Any, Dict, Optional
import requests


MIRRORNODE_ENDPOINTS = {
    "testnet": "https://testnet.mirrornode.hedera.com/api/v1",
    "mainnet": "https://mainnet-public.mirrornode.hedera.com/api/v1",
}


class HederaMirrorNodeClient:
    """A minimal, typed, read-only client for Hedera Mirror Node."""

    def __init__(self, env: str = "testnet", session: Optional[requests.Session] = None):
        """
        :param env: "testnet" or "mainnet"
        :param session: Optional requests.Session for connection reuse
        """
        if env not in MIRRORNODE_ENDPOINTS:
            raise ValueError("env must be 'testnet' or 'mainnet'")
        self.base_url = MIRRORNODE_ENDPOINTS[env]
        self._session = session or requests.Session()

    def _get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{self.base_url}/{path.lstrip('/')}"
        resp = self._session.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()

    def get_account(self, account_id: str) -> Dict[str, Any]:
        """
        Get account information (balances, staking info).
        :param account_id: Hedera account in the form "0.0.x"
        """
        return self._get(f"accounts/{account_id}")

    def get_account_balances(self, account_id: str) -> Dict[str, Any]:
        """
        Get account balances.
        """
        return self._get(f"accounts/{account_id}/balances")

    def get_transactions_for_account(self, account_id: str, limit: int = 25) -> Dict[str, Any]:
        """
        List transactions affecting an account.
        """
        params = {"account.id": account_id, "limit": limit}
        return self._get("transactions", params=params)

    def get_transaction(self, transaction_id: str) -> Dict[str, Any]:
        """
        Get a single transaction by transaction id (e.g. "0.0.x@timestamp").
        """
        return self._get(f"transactions/{transaction_id}")