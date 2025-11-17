"""
HederaHCSLogger.py

Client-side helper to prepare structured compliance events for Hedera Consensus Service (HCS).
This module only formats messages and provides publish-ready payloads; it does not hold any private keys
or perform HCS publishes. The formatted payloads are safe to forward to a backend or HCS publisher service.
"""

from typing import Any, Dict, Optional
import json
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class ComplianceEvent:
    event_type: str
    timestamp: str
    actor: str
    payload: Dict[str, Any]
    metadata: Optional[Dict[str, Any]] = None

    def to_json(self) -> str:
        return json.dumps(asdict(self), separators=(",", ":"), sort_keys=True)


class HCSLogger:
    """
    HCSLogger formats structured compliance events suitable for publication to HCS.
    It never publishes directly. Use a secure backend to perform the actual HCS publish.
    """

    def __init__(self, topic_id: str = "0.0.0"):
        self.topic_id = topic_id

    def format_event(self, event_type: str, actor: str, payload: Dict[str, Any], metadata: Optional[Dict[str, Any]] = None) -> ComplianceEvent:
        """
        Create a ComplianceEvent object.
        """
        return ComplianceEvent(
            event_type=event_type,
            timestamp=datetime.utcnow().isoformat() + "Z",
            actor=actor,
            payload=payload,
            metadata=metadata,
        )

    def prepare_publish_payload(self, event: ComplianceEvent) -> Dict[str, Any]:
        """
        Prepare a publish payload that a secure backend or HCS publisher service can consume.
        Returns a dictionary with topic_id and message bytes (base64 or raw).
        """
        message = event.to_json().encode("utf-8")
        return {
            "topic_id": self.topic_id,
            "message": message.decode("utf-8"),
            "encoding": "utf-8",
            "metadata": {"schema": "zkOrigoPlus.v1.compliance_event"},
        }