# CLI Regression Root Cause Analysis

## Exact Root Cause
The root cause of the regression was two-fold:
1. **Module-level side effects**: Logging initialization (specifically creating `multiprocessing.Queue` and `QueueListener`) occurred during module import, causing issues with `Click` environment introspection during `CliRunner` tests.
2. **Improper Entry Point & prog_name**: The lack of a explicitly defined `prog_name` and the way the CLI group was structured led `Click` to use the testing framework's name (`pytest`) as the program name instead of the CLI's name (`nu`).

## Patch Summary
- **Refactored Logging**: Converted logging initialization into lazy-loading functions (`get_log_queue`, `get_logger`) and removed all module-level execution.
- **Improved CLI Registration**: Explicitly defined `prog_name="nu"` within the group and refined the subcommand registration structure to ensure `Click` correctly identifies commands and arguments, even when tested.
- **Thread Lifecycle**: Enhanced `NetworkMonitor` cleanup in `src/nmap_unleashed/monitor/net_monitor.py` by using `join(timeout=2.0)` in the `stop()` method to prevent thread leaks during test teardown.

## Before/After Test Counts
- **Before**: 89 passed, 6 failed (due to CLI argument routing and thread hang)
- **After**: 95 passed, 0 failed

## Thread Inventory
- **_monitor**: `NetworkMonitor` uses a `threading.Thread` with `daemon=True` for loop monitoring.
- **Cleanup**: `NetworkMonitor.stop()` now joins this thread with a timeout.

## Final Validation
- All `tests/*.py` pass.
- No hanging threads detected via `threading.enumerate()`.
- CLI correctly parses `nu scan <targets>`.
