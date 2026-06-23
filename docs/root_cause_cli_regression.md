# Root Cause Analysis: CLI Regression

## Exact Root Cause
The incorrect usage output `Usage: -c [OPTIONS]` (likely a misinterpretation of `Usage: cli [OPTIONS]`) arises from two issues:
1.  **Improper Entry Point**: `pyproject.toml` points to `nmap_unleashed.cli:main`, but `src/nmap_unleashed/cli.py` lacks a `main()` function, and the `cli` group is not correctly exposed as the entry point.
2.  **Import-Time Side Effects**: `src/nmap_unleashed/cli.py` performs logging initialization (`multiprocessing.Queue`, `setup_queue_listener`) at module import time. This can cause issues with CLI framework initialization, especially in test environments (`CliRunner`).
3.  **Monitor Lifecycle**: While `NetworkMonitor.start()` is defined, it is not explicitly called, but the side-effect imports could trigger unexpected behavior if they initialize dependent components (like logging queues) that interact with thread spawning.

## Affected Files
- `src/nmap_unleashed/cli.py`
- `pyproject.toml`

## Proposed Fix
1.  **Refactor Entry Point**: Add a `main()` function to `src/nmap_unleashed/cli.py` that invokes `cli()`.
2.  **Move Initialization**: Move logging initialization (`log_queue`, `listener`, `logger`) from module-level import time into the `main()` function to ensure it runs only when the CLI is invoked.
3.  **Lifecycle Management**: Ensure that `NetworkMonitor` (if used) is started and stopped within the context of the command, ensuring proper cleanup of background threads.
