from unittest.mock import MagicMock, patch
from nmap_unleashed.core.process_pool import ProcessPool
from nmap_unleashed.core.scan_job import ScanJob
from nmap_unleashed.core.models import ScanJobStatus
import subprocess


@patch("subprocess.Popen")
def test_cleanup_normal_completion(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob("1", "127.0.0.1", [])
    mock_process = MagicMock()
    mock_process.poll.return_value = 0
    mock_process.communicate.return_value = ("ok", "")
    mock_process.returncode = 0
    mock_popen.return_value = mock_process

    pool.execute_job(job)
    pool.poll()

    assert len(pool.running_jobs) == 0
    assert job.status == ScanJobStatus.COMPLETED


@patch("subprocess.Popen")
def test_cleanup_on_terminate(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob("1", "127.0.0.1", [])
    mock_process = MagicMock()
    mock_popen.return_value = mock_process

    pool.execute_job(job)
    pool.terminate_all()

    mock_process.terminate.assert_called_once()
    # verify wait was called
    assert mock_process.wait.called
    assert len(pool.running_jobs) == 0
    assert job.status == ScanJobStatus.CANCELLED


@patch("subprocess.Popen")
def test_cleanup_force_kill(mock_popen: MagicMock) -> None:
    pool = ProcessPool()
    job = ScanJob("1", "127.0.0.1", [])
    mock_process = MagicMock()
    # Simulate timeout on wait
    mock_process.wait.side_effect = subprocess.TimeoutExpired(cmd="nmap", timeout=2)
    mock_popen.return_value = mock_process

    pool.execute_job(job)
    pool.terminate_all()

    mock_process.kill.assert_called_once()
    assert len(pool.running_jobs) == 0
