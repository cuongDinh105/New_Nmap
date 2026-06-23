from unittest.mock import MagicMock, patch
from nmap_unleashed.core.process_pool import ProcessPool
from nmap_unleashed.core.scan_job import ScanJob
from nmap_unleashed.core.models import ScanJobStatus


@patch("subprocess.Popen")
def test_execute_job(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob(job_id="1", target="127.0.0.1", arguments=[])

    mock_process = MagicMock()
    mock_process.pid = 1234
    mock_popen.return_value = mock_process

    pool.execute_job(job)

    assert job.status == ScanJobStatus.RUNNING
    assert job.pid == 1234
    assert "1" in pool.running_jobs


@patch("subprocess.Popen")
def test_poll_finished(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob(job_id="1", target="127.0.0.1", arguments=[])

    mock_process = MagicMock()
    mock_process.poll.return_value = 0
    mock_process.communicate.return_value = ("stdout", "stderr")
    mock_process.returncode = 0
    mock_popen.return_value = mock_process

    pool.execute_job(job)
    pool.poll()

    assert job.status == ScanJobStatus.COMPLETED
    assert job.stdout == "stdout"
    assert len(pool.running_jobs) == 0
    assert len(pool.completed_jobs) == 1


@patch("subprocess.Popen")
def test_poll_failed_return_code(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob("1", "127.0.0.1", [])
    mock_process = MagicMock()
    mock_process.poll.return_value = 1
    mock_process.communicate.return_value = ("", "error")
    mock_process.returncode = 1
    mock_popen.return_value = mock_process

    pool.execute_job(job)
    pool.poll()

    assert job.status == ScanJobStatus.FAILED
    assert job.failure_reason is not None
    assert "Nmap exited with code 1" in job.failure_reason


@patch("subprocess.Popen")
def test_execute_job_nmap_missing(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob(job_id="1", target="127.0.0.1", arguments=[])
    mock_popen.side_effect = FileNotFoundError()

    pool.execute_job(job)

    assert job.status == ScanJobStatus.FAILED
    assert "Nmap executable not found" in job.stderr
    assert len(pool.completed_jobs) == 1


@patch("subprocess.Popen")
def test_execute_job_exception(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob(job_id="1", target="127.0.0.1", arguments=[])
    mock_popen.side_effect = Exception("General error")

    pool.execute_job(job)

    assert job.status == ScanJobStatus.FAILED
    assert "General error" in job.stderr
    assert len(pool.completed_jobs) == 1


def test_poll_no_jobs() -> None:
    pool = ProcessPool()
    pool.poll()  # Should not raise
    assert len(pool.completed_jobs) == 0


def test_terminate_all() -> None:
    pool = ProcessPool()
    job = ScanJob(job_id="1", target="127.0.0.1", arguments=[])
    mock_process = MagicMock()
    pool.running_jobs["1"] = (job, mock_process)

    pool.terminate_all()

    mock_process.terminate.assert_called_once()
    assert len(pool.running_jobs) == 0
    assert job.status == ScanJobStatus.CANCELLED
