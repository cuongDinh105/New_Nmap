import threading
import time
from datetime import datetime
from typing import Optional, Any
import psutil

from nmap_unleashed.logger import logger
from nmap_unleashed.monitor.alerts import AlertEngine
from nmap_unleashed.monitor.models import NetworkStats


class NetworkMonitor:
    def __init__(self, warning_threshold: float, interval: int = 1):
        self.warning_threshold = warning_threshold
        self.interval = interval
        self.alert_engine = AlertEngine()
        self._running = False
        self._paused = False
        self._thread: Optional[threading.Thread] = None
        self._last_stats: Optional[Any] = None
        self._last_time: Optional[float] = None
        self.current_stats: Optional[NetworkStats] = None

    def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._last_stats = psutil.net_io_counters()
        self._last_time = time.time()
        self._thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self._thread.start()
        logger.info("Network monitor started.")

    def stop(self) -> None:
        self._running = False
        if self._thread:
            self._thread.join(timeout=2.0)
            if self._thread.is_alive():
                logger.warning("Network monitor thread did not stop in time.")
        logger.info("Network monitor stopped.")

    def pause(self) -> None:
        self._paused = True

    def resume(self) -> None:
        self._paused = False
        self._last_stats = psutil.net_io_counters()
        self._last_time = time.time()

    def _monitor_loop(self) -> None:
        while self._running:
            if not self._paused:
                self._sample()
            time.sleep(self.interval)

    def _sample(self) -> None:
        try:
            now = time.time()
            stats = psutil.net_io_counters()

            if self._last_stats is None or self._last_time is None:
                self._last_stats = stats
                self._last_time = now
                return

            delta_time = now - self._last_time
            if delta_time == 0:
                return

            upload_kb = (stats.bytes_sent - self._last_stats.bytes_sent) / 1024
            download_kb = (stats.bytes_recv - self._last_stats.bytes_recv) / 1024

            upload_kbps = upload_kb / delta_time
            download_kbps = download_kb / delta_time
            total_kbps = upload_kbps + download_kbps

            self.current_stats = NetworkStats(
                timestamp=datetime.fromtimestamp(now),
                bytes_sent=stats.bytes_sent,
                bytes_recv=stats.bytes_recv,
                upload_kbps=upload_kbps,
                download_kbps=download_kbps,
                total_kbps=total_kbps,
            )

            self.alert_engine.check_threshold(
                total_kbps,
                self.warning_threshold,
                f"Network throughput exceeded threshold: {total_kbps:.2f} KB/s",
            )

            self._last_stats = stats
            self._last_time = now

        except Exception as e:
            logger.error(f"Error sampling network stats: {e}", exc_info=True)
