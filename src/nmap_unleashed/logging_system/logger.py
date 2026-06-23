import logging
import logging.handlers
from typing import Any
from nmap_unleashed.logging_system.config import APP_LOG, ERROR_LOG, ROTATION_BYTES, BACKUP_COUNT, LOG_DIR
from nmap_unleashed.logging_system.handlers import JSONFormatter

def setup_logger(name: str = "nmap_unleashed") -> logging.Logger:
    # This is for the worker processes.
    # It just forwards to the queue.
    root = logging.getLogger(name)
    root.setLevel(logging.DEBUG)
    return root

def setup_queue_listener(queue: Any) -> logging.handlers.QueueListener:
    # Create logs directory
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    
    # Define handlers for the main process
    file_handler = logging.handlers.RotatingFileHandler(
        APP_LOG, maxBytes=ROTATION_BYTES, backupCount=BACKUP_COUNT
    )
    file_handler.setFormatter(JSONFormatter())
    
    error_handler = logging.handlers.RotatingFileHandler(
        ERROR_LOG, maxBytes=ROTATION_BYTES, backupCount=BACKUP_COUNT
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(JSONFormatter())
    
    # Define QueueListener
    listener = logging.handlers.QueueListener(queue, file_handler, error_handler)
    
    return listener

def setup_worker_logger(queue: Any, name: str = "nmap_unleashed") -> logging.Logger:
    root = logging.getLogger(name)
    root.setLevel(logging.DEBUG)
    handler = logging.handlers.QueueHandler(queue)
    root.addHandler(handler)
    return root
