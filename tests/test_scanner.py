from typing import Any
from unittest.mock import MagicMock, patch
from nmap_unleashed.core.scanner import Scanner
from nmap_unleashed.core.scan_job import ScanJob
from nmap_unleashed.core.models import ScanJobStatus


def test_scanner_enqueue() -> None:
    scanner = Scanner()
    job_id = scanner.enqueue("127.0.0.1", ["-sV"])
    assert job_id in scanner.all_jobs
    assert len(scanner.queued_jobs) == 1
    assert scanner.queued_jobs[0].target == "127.0.0.1"


@patch("nmap_unleashed.core.scanner.ProcessPool")
def test_scanner_start(mock_pool_cls: MagicMock) -> None:
    mock_pool = mock_pool_cls.return_value
    mock_pool.max_workers = 4
    mock_pool.running_jobs = {}

    scanner = Scanner(threads=4)
    scanner.enqueue("127.0.0.1", [])

    # Simulate first job starting and finishing
    def side_effect(*args: Any, **kwargs: Any) -> None:
        if scanner.queued_jobs:
            job = scanner.queued_jobs[0]  # peek
            mock_pool.running_jobs[job.job_id] = (job, MagicMock())
            scanner.queued_jobs.pop(0)
        else:
            mock_pool.running_jobs.clear()

    mock_pool.execute_job.side_effect = side_effect

    scanner.start()

    assert mock_pool.execute_job.called
    assert len(scanner.queued_jobs) == 0


def test_scanner_stop() -> None:
    scanner = Scanner()
    scanner.pool = MagicMock()
    scanner.enqueue("127.0.0.1", [])

    scanner.stop()

    assert len(scanner.queued_jobs) == 0
    scanner.pool.terminate_all.assert_called_once()


def test_scanner_get_jobs() -> None:
    scanner = Scanner()
    job = MagicMock()
    job.status = ScanJobStatus.COMPLETED
    scanner.pool.completed_jobs = [job]

    assert len(scanner.get_completed_jobs()) == 1


def test_scanner_get_running_queued() -> None:
    scanner = Scanner()
    job_running = ScanJob("1", "127.0.0.1", [])
    scanner.pool.running_jobs["1"] = (job_running, MagicMock())

    job_queued = ScanJob("2", "127.0.0.2", [])
    scanner.queued_jobs.append(job_queued)

    assert len(scanner.get_running_jobs()) == 1
    assert len(scanner.get_queued_jobs()) == 1
    assert scanner.get_queued_jobs()[0].job_id == "2"
    assert scanner.get_running_jobs()[0].job_id == "1"


def test_scanner_get_failed_jobs() -> None:
    scanner = Scanner()
    job = MagicMock()
    job.status = ScanJobStatus.FAILED
    scanner.pool.completed_jobs = [job]

    assert len(scanner.get_failed_jobs()) == 1
