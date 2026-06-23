from datetime import datetime, timedelta
from typing import List, Optional
from nmap_unleashed.monitor.models import AlertEvent, AlertSeverity
from nmap_unleashed.logger import logger


class AlertEngine:
    def __init__(self, suppression_interval: int = 60):
        self.suppression_interval = suppression_interval
        self.alert_history: List[AlertEvent] = []
        self.last_alert_time: Optional[datetime] = None

    def check_threshold(
        self, actual_value: float, threshold: float, message: str
    ) -> Optional[AlertEvent]:
        """Checks if the actual value exceeds the threshold and returns an alert if it does."""
        if actual_value <= threshold:
            return None

        # Check for duplicate suppression
        now = datetime.now()
        if self.last_alert_time and (now - self.last_alert_time) < timedelta(
            seconds=self.suppression_interval
        ):
            logger.debug("Alert suppressed: duplicate.")
            return None

        alert = AlertEvent(
            timestamp=now,
            severity=AlertSeverity.WARNING,
            threshold=threshold,
            actual_value=actual_value,
            message=message,
        )

        self.alert_history.append(alert)
        self.last_alert_time = now
        logger.warning(f"Alert generated: {message} ({actual_value} > {threshold})")
        return alert

    def get_history(self) -> List[AlertEvent]:
        return self.alert_history
