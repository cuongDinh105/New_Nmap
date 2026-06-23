from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any, Dict

class EventType(Enum):
    SCAN_STARTED = "scan_started"
    SCAN_COMPLETED = "scan_completed"
    SCAN_FAILED = "scan_failed"
    SCAN_TIMEOUT = "scan_timeout"
    SCAN_CANCELLED = "scan_cancelled"
    DASHBOARD_STARTED = "dashboard_started"
    DASHBOARD_STOPPED = "dashboard_stopped"
    NETWORK_THRESHOLD_EXCEEDED = "network_threshold_exceeded"
    PRESET_CREATED = "preset_created"
    PRESET_DELETED = "preset_deleted"
    PRESET_IMPORTED = "preset_imported"
    PRESET_EXPORTED = "preset_exported"
    MERGE_STARTED = "merge_started"
    MERGE_COMPLETED = "merge_completed"
    MERGE_FAILED = "merge_failed"
    TOR_STARTED = "tor_started"
    TOR_STOPPED = "tor_stopped"
    TOR_FAILED = "tor_failed"
    TOR_HEALTH_CHECK_FAILED = "tor_health_check_failed"
    PROXYCHAINS_MISSING = "proxychains_missing"
    DNS_LEAK_RISK = "dns_leak_risk"
    SAFE_MODE_OVERRIDE = "safe_mode_override"
    CLI_ERROR = "cli_error"

@dataclass
class LogEntry:
    timestamp: datetime
    level: str
    component: str
    event: EventType
    message: str
    correlation_id: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def validate_metadata(self) -> None:
        for key, value in self.metadata.items():
            if not isinstance(value, (str, int, float, bool, type(None))):
                raise ValueError(f"Metadata value for '{key}' must be primitive, got {type(value)}")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "timestamp": self.timestamp.isoformat(),
            "level": self.level,
            "component": self.component,
            "event": self.event.value,
            "message": self.message,
            "correlation_id": self.correlation_id,
            "metadata": self.metadata,
        }

