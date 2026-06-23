import multiprocessing
import logging
from nmap_unleashed.logging_system.logger import setup_queue_listener, setup_worker_logger
from typing import Any

log_queue: multiprocessing.Queue[Any] = multiprocessing.Queue(-1)
listener: logging.handlers.QueueListener | None = None
logger: logging.Logger = logging.getLogger("nmap_unleashed")

def init_logging() -> None:
    global listener, logger
    listener = setup_queue_listener(log_queue)
    logger = setup_worker_logger(log_queue)
    logger.info("Nmap Unleashed starting...")
