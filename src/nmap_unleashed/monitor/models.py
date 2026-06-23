from dataclasses import dataclass
from datetime import datetime
from enum import Enum


@dataclass
class NetworkStats:
    timestamp: datetime
    bytes_sent: int
    bytes_recv: int
    upload_kbps: float
    download_kbps: float
    total_kbps: float


class AlertSeverity(Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"


@dataclass
class AlertEvent:
    timestamp: datetime
    severity: AlertSeverity
    threshold: float
    actual_value: float
    message: str
