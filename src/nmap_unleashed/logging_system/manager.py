import multiprocessing
import logging
from typing import Any, Optional
from nmap_unleashed.logging_system.logger import setup_queue_listener, setup_worker_logger

class LoggingManager:
    def __init__(self) -> None:
        self.queue: Any = multiprocessing.Queue(-1)
        self.listener: Optional[logging.handlers.QueueListener] = None
        self.logger: logging.Logger = setup_worker_logger(self.queue)
        self.is_running = False

    def start(self) -> None:
        if not self.is_running:
            print("DEBUG: Initializing and starting listener")
            self.listener = setup_queue_listener(self.queue)
            self.listener.start()
            self.is_running = True
        else:
            print("DEBUG: Listener already running")

    def stop(self) -> None:
        if self.is_running and self.listener:
            for handler in self.logger.handlers[:]:
                if isinstance(handler, logging.handlers.QueueHandler):
                    self.logger.removeHandler(handler)
            
            self.listener.stop()
            logging.shutdown()
            
            if hasattr(self.listener, '_thread') and self.listener._thread and self.listener._thread.is_alive():
                self.listener._thread.join(timeout=2.0)
            self.listener = None
            self.is_running = False

    def reset(self) -> None:
        self.stop()
        global _logging_manager
        _logging_manager = None

_logging_manager: Optional[LoggingManager] = None

def get_logging_manager() -> LoggingManager:
    global _logging_manager
    if _logging_manager is None:
        _logging_manager = LoggingManager()
    return _logging_manager
