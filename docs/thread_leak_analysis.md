# Thread Leak Analysis

## Thread Inventory

- **Thread-1 (_monitor)**: 
  - **Class**: `NetworkMonitor`
  - **File**: `src/nmap_unleashed/monitor/net_monitor.py`
  - **Creation**: `start()` method calls `self._thread.start()`.
  - **Daemon Status**: `daemon=True` ensures the thread doesn't block the main process on shutdown.
  - **Cleanup**: `stop()` method now explicitly calls `join(timeout=2.0)` to ensure thread termination.

- **QueueFeederThread**:
  - **Class**: `multiprocessing.Queue` listener.
  - **Lifecycle**: Managed by `logging.handlers.QueueListener`.
  - **Cleanup**: `stop_all()` explicitly calls `listener.stop()` to ensure termination.

## Findings
- Previous failures were due to `Thread-1` not being joined correctly, leading to hangs when tests finished.
- Implementation of explicit `stop()` with `join()` handles the cleanup gracefully.
