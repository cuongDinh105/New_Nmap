from unittest.mock import MagicMock, patch

from nmap_unleashed.core.models import ScanJobStatus
from nmap_unleashed.core.scanner import Scanner


@patch("subprocess.Popen")
def test_long_running_job(mock_popen: MagicMock) -> None:
    """Verifies that RUNNING state is maintained for multiple polls."""

    class LongProcess:
        def __init__(self) -> None:
            self.pid = 123
            self.returncode = 0
            self.poll_count = 0

        def poll(self) -> int | None:
            self.poll_count += 1
            if self.poll_count < 10:
                return None
            return 0

        def communicate(self) -> tuple[str, str]:
            return "done", ""

    mock_popen.side_effect = lambda *args, **kwargs: LongProcess()

    scanner = Scanner(threads=1)
    scanner.enqueue("127.0.0.1", [])

    # We can't use scanner.start() directly because it will run to completion.
    # Instead, we'll manually step through it to verify states.

    job_id = scanner.get_queued_jobs()[0].job_id
    job = scanner.all_jobs[job_id]

    # Step 1: Execute
    scanner.pool.execute_job(job)
    scanner.queued_jobs.pop(0)
    assert job.status == ScanJobStatus.RUNNING

    # Step 2: Poll multiple times
    for _ in range(5):
        scanner.pool.poll()
        assert job.status == ScanJobStatus.RUNNING
        assert len(scanner.pool.running_jobs) == 1

    # Step 3: Finish
    for _ in range(10):
        scanner.pool.poll()

    assert job.status == ScanJobStatus.COMPLETED  # type: ignore
    assert job.duration > 0
