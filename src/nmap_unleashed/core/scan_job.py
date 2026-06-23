from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional, Any
from nmap_unleashed.core.models import ScanJobStatus


@dataclass
class ScanJob:
    job_id: str
    target: str
    arguments: List[str]
    status: ScanJobStatus = ScanJobStatus.QUEUED
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    pid: Optional[int] = None
    return_code: Optional[int] = None
    stdout: str = ""
    stderr: str = ""
    duration: float = 0.0
    failure_reason: Optional[str] = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "job_id": self.job_id,
            "target": self.target,
            "arguments": self.arguments,
            "status": self.status.value,
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "pid": self.pid,
            "return_code": self.return_code,
            "stdout": self.stdout,
            "stderr": self.stderr,
            "duration": self.duration,
            "failure_reason": self.failure_reason,
        }
