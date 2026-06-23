from dataclasses import dataclass, field
from typing import List, Optional
from nmap_unleashed.core.scanner import Scanner
from nmap_unleashed.monitor.net_monitor import NetworkMonitor
from nmap_unleashed.monitor.models import AlertEvent


@dataclass
class DashboardState:
    running_jobs: List[str]
    queued_jobs: List[str]
    total_jobs: int
    progress: int
    upload_kbps: float = 0.0
    download_kbps: float = 0.0
    total_kbps: float = 0.0
    active_alerts: List[AlertEvent] = field(default_factory=list)


class DashboardController:
    def __init__(self, scanner: Scanner, monitor: Optional[NetworkMonitor] = None):
        self.scanner = scanner
        self.monitor = monitor

    def get_state(self) -> DashboardState:
        running = self.scanner.get_running_jobs()
        queued = self.scanner.get_queued_jobs()
        completed = self.scanner.get_completed_jobs()
        failed = self.scanner.get_failed_jobs()
        cancelled = self.scanner.get_cancelled_jobs()

        running_list = [f"RUNNING: {job.target} (PID: {job.pid})" for job in running]
        queued_list = [f"QUEUED: {job.target}" for job in queued]

        total = (
            len(running) + len(queued) + len(completed) + len(failed) + len(cancelled)
        )
        progress = len(completed) + len(failed) + len(cancelled)

        upload, download, total_kbps, alerts = 0.0, 0.0, 0.0, []
        if self.monitor and self.monitor.current_stats:
            upload = self.monitor.current_stats.upload_kbps
            download = self.monitor.current_stats.download_kbps
            total_kbps = self.monitor.current_stats.total_kbps
            alerts = self.monitor.alert_engine.get_history()

        return DashboardState(
            running_jobs=running_list,
            queued_jobs=queued_list,
            total_jobs=total,
            progress=progress,
            upload_kbps=upload,
            download_kbps=download,
            total_kbps=total_kbps,
            active_alerts=alerts,
        )
