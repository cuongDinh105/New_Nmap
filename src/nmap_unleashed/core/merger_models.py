from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Any

@dataclass
class MergedHost:
    ip: str
    ports: Dict[str, Any] = field(default_factory=dict)
    last_seen: datetime = datetime.min
    # Store other host properties here

@dataclass
class MergedScan:
    hosts: Dict[str, MergedHost] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)

@dataclass
class MergeResult:
    success: bool
    processed_files: List[str] = field(default_factory=list)
    failed_files: List[str] = field(default_factory=list)
    host_count: int = 0

@dataclass
class MergeStatistics:
    total_files: int = 0
    total_hosts: int = 0
    duplicate_hosts: int = 0
    errors: int = 0
