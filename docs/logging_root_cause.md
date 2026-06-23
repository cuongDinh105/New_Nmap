src/nmap_unleashed/logging_system/logger.py:15:def setup_queue_listener(queue: multiprocessing.Queue) -> logging.handlers.QueueListener:
src/nmap_unleashed/logging_system/logger.py:32:    listener = logging.handlers.QueueListener(queue, file_handler, error_handler)
src/nmap_unleashed/logging_system/manager.py:16:            print(f"DEBUG: Initializing and starting listener")
src/nmap_unleashed/logging_system/manager.py:17:            self.listener = setup_queue_listener(self.queue)
src/nmap_unleashed/logging_system/manager.py:18:            self.listener.start()
src/nmap_unleashed/logging_system/init_logging.py:14:    listener = setup_queue_listener(log_queue)
