# Resource Leak Audit

| Resource | Created In | Cleanup Method | Verified |
| -------- | ---------- | -------------- | -------- |
| `multiprocessing.Queue` | `LoggingManager.__init__` | Not explicitly closed | No |
| `subprocess.Popen` | `ProcessPool.execute_job` | `terminate()`, `wait()` | Yes |
| `QueueListener` (Thread) | `LoggingManager.start()` | `stop()`, `join()` | Yes |
| `DashboardApp` | `cli.py` (lazy) | `app.run()` | Yes |
| `ThreadPoolExecutor` | N/A | N/A | N/A |
| `ProcessPoolExecutor`| N/A | N/A | N/A |

### Notes:
- `multiprocessing.Queue` should have `close()` and `join_thread()` called in `LoggingManager.stop()`.
- `subprocess.Popen` processes are terminated in `ProcessPool.terminate_all()`.
- `QueueListener` thread is explicitly joined in `LoggingManager.stop()`.
