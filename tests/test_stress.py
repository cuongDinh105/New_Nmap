from unittest.mock import MagicMock, patch
from nmap_unleashed.core.scanner import Scanner


@patch("subprocess.Popen")
def test_scanner_stress_100_jobs(mock_popen: MagicMock) -> None:
    """Stress test with 100 jobs to ensure stability and queue integrity."""

    # Mock fast completion
    class MockProcess:
        def __init__(self) -> None:
            self.pid = 123
            self.returncode = 0
            self.polled_count = 0

        def poll(self) -> int | None:
            self.polled_count += 1
            if self.polled_count > 1:  # Finish on second poll
                return 0
            return None

        def communicate(self) -> tuple[str, str]:
            return "output", ""

    mock_popen.side_effect = lambda *args, **kwargs: MockProcess()

    num_jobs = 100
    scanner = Scanner(threads=8)
    for i in range(num_jobs):
        scanner.enqueue(f"192.168.1.{i}", [])

    # Run the scanner
    scanner.start()

    completed = scanner.get_completed_jobs()
    failed = scanner.get_failed_jobs()

    assert len(completed) == num_jobs
    assert len(failed) == 0
    assert len(scanner.queued_jobs) == 0
    assert len(scanner.pool.running_jobs) == 0
