from nmap_unleashed.monitor.alerts import AlertEngine
from nmap_unleashed.monitor.models import AlertSeverity


def test_alert_generation() -> None:
    engine = AlertEngine(suppression_interval=0)
    alert = engine.check_threshold(2000.0, 1000.0, "Too high")
    assert alert is not None
    assert alert.severity == AlertSeverity.WARNING
    assert alert.actual_value == 2000.0


def test_alert_suppression() -> None:
    engine = AlertEngine(suppression_interval=60)

    # First alert
    alert1 = engine.check_threshold(2000.0, 1000.0, "Too high")
    assert alert1 is not None

    # Second alert immediately should be suppressed
    alert2 = engine.check_threshold(2000.0, 1000.0, "Too high")
    assert alert2 is None
    assert len(engine.get_history()) == 1
