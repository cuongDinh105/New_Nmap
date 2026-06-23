from nmap_unleashed.core.scan_job import ScanJob
from nmap_unleashed.core.models import ScanJobStatus
from datetime import datetime


def test_scan_job_init() -> None:
    job = ScanJob(job_id="1", target="127.0.0.1", arguments=["-sV"])
    assert job.job_id == "1"
    assert job.target == "127.0.0.1"
    assert job.arguments == ["-sV"]
    assert job.status == ScanJobStatus.QUEUED


def test_scan_job_to_dict() -> None:
    job = ScanJob(job_id="1", target="127.0.0.1", arguments=["-sV"])
    job.status = ScanJobStatus.RUNNING
    job.start_time = datetime(2026, 5, 31, 10, 0, 0)

    d = job.to_dict()
    assert d["job_id"] == "1"
    assert d["status"] == "RUNNING"
    assert d["start_time"] == "2026-05-31T10:00:00"
