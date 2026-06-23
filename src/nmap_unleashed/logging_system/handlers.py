import json
import logging
from datetime import datetime
from nmap_unleashed.logging_system.models import LogEntry

class JSONFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        # If the message is a LogEntry, use its to_dict
        if isinstance(record.msg, LogEntry):
            return json.dumps(record.msg.to_dict())
        
        # Fallback for standard logging calls
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "component": record.name,
            "message": record.getMessage(),
        }
        return json.dumps(log_record)
