import logging
from nmap_unleashed.logging_system.manager import get_logging_manager

def test_queue_handler_removed():
    manager = get_logging_manager()
    manager.start()
    
    # Verify handler is attached
    assert any(isinstance(h, logging.handlers.QueueHandler) for h in manager.logger.handlers)
    
    manager.stop()
    
    # Verify handler is removed
    assert not any(isinstance(h, logging.handlers.QueueHandler) for h in manager.logger.handlers)

def test_queue_listener_thread_terminated():
    manager = get_logging_manager()
    manager.start()
    
    listener = manager.listener
    thread = listener._thread
    assert thread.is_alive()
    
    manager.stop()
    
    # Verify thread is no longer alive
    assert not thread.is_alive()

def test_stop_idempotency():
    manager = get_logging_manager()
    manager.start()
    
    manager.stop()
    manager.stop()  # Should not raise exception
    
    assert not manager.is_running
    assert manager.listener is None

def test_no_handler_leak():
    manager = get_logging_manager()
    # Ensure starting and stopping multiple times doesn't leak handlers
    for _ in range(3):
        manager.start()
        manager.stop()
    
    assert not any(isinstance(h, logging.handlers.QueueHandler) for h in manager.logger.handlers)
