import time
from unittest.mock import MagicMock, patch
from nmap_unleashed.monitor.net_monitor import NetworkMonitor


@patch("psutil.net_io_counters")
def test_monitor_throughput_calculation(mock_net: MagicMock) -> None:
    # Mock psutil stats
    # Initial state
    mock_net.return_value = MagicMock(bytes_sent=1024, bytes_recv=1024)

    monitor = NetworkMonitor(warning_threshold=100.0, interval=1)
    try:
        # Second state after 1 second (1024 bytes sent/recv added)
        # Actually mock_net needs to be called twice in sequence
        stats1 = MagicMock(bytes_sent=1024, bytes_recv=1024)
        stats2 = MagicMock(bytes_sent=2048, bytes_recv=2048)
        mock_net.side_effect = [stats1, stats2]

        monitor.start()
        time.sleep(0.5)  # Wait for loop
        monitor._sample()

        assert monitor.current_stats is not None
        # 1024 bytes added = 1 KB. 1 second interval ~ 1 KB/s?
        # Wait, the delta in the test will be based on mock_net side effect
        # and time.time() delta.
        assert monitor.current_stats.total_kbps > 0
        # The threshold is 100.0, the calculated throughput will be very high due to small delta_time
        assert len(monitor.alert_engine.get_history()) == 1
    finally:
        monitor.stop()
