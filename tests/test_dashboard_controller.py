from unittest.mock import MagicMock
from nmap_unleashed.ui.dashboard_controller import DashboardController


def test_dashboard_controller_state() -> None:
    scanner = MagicMock()

    # Mock scanner state
    job_running = MagicMock()
    job_running.target = "127.0.0.1"
    job_running.pid = 123

    scanner.get_running_jobs.return_value = [job_running]
    scanner.get_queued_jobs.return_value = []
    scanner.get_completed_jobs.return_value = []
    scanner.get_failed_jobs.return_value = []
    scanner.get_cancelled_jobs.return_value = []

    controller = DashboardController(scanner)
    state = controller.get_state()

    assert len(state.running_jobs) == 1
    assert "RUNNING: 127.0.0.1 (PID: 123)" in state.running_jobs
    assert state.total_jobs == 1
    assert state.progress == 0
