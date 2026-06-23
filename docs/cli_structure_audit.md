# CLI Structure Audit Report

## 1. Exact Decorators

- **`cli`**: `@click.group()`
- **`scan`**: `@cli.command(name="scan")`
- **`merge`**: `@cli.command(name="merge")`
- **`preset`**: `@cli.group()`

## 2. Registration Path

The subcommands are attached to the `cli` group object using the `@cli.command()` and `@cli.group()` decorators:

```python
@click.group()
@click.pass_context
def cli(ctx: click.Context) -> None:
    # ...

@cli.command(name="scan")
def scan(...) -> None:
    # ...

@cli.group()
def preset() -> None:
    # ...
```

## 3. Entry Chain

When importing `cli` from `nmap_unleashed.cli`:

- **Imported Object**: `cli` is a `click.core.Group` object created by the `@click.group()` decorator.

## 4. Explain Usage Output

The `Usage: -c [OPTIONS]` output in Click occurs when the `prog_name` is set to `-c`. This typically happens when the script is invoked as `python -c '...'` or similar, which sets `sys.argv[0]` to `-c`.

In this project, the import-time side effects in `src/nmap_unleashed/cli.py` initialize logging:

```python
# Initialize logging queue
log_queue = multiprocessing.Queue(-1)
listener = setup_queue_listener(log_queue)
logger = setup_worker_logger(log_queue)
```

`setup_queue_listener` calls `listener.start()`. If the testing environment (or the entry point mechanism) inadvertently triggers module import while `sys.argv[0]` is `-c` (perhaps due to how the test runner or a wrapper script executes the module), Click captures `-c` as the `prog_name`.

## 5. Monitor Thread Audit

- **Source File**: `src/nmap_unleashed/monitor/net_monitor.py`
- **Source Function**: `_monitor_loop`
- **Thread Start**: `NetworkMonitor.start()` calls `self._thread.start()`.
- **Thread Stop**: `NetworkMonitor.stop()` calls `self._thread.join()`.
- **Daemon Status**: `self._thread = threading.Thread(target=self._monitor_loop, daemon=True)` (Yes, `daemon=True`).
- **Join Status**: `join()` is present in `stop()`.

## 6. Final Decision

**B. Additional root cause exists**

The primary root cause is the combination of:
1.  **Import-Time Side Effects**: Executing `multiprocessing.Queue` and `listener.start()` at the module level interferes with the CLI environment during testing and potentially even during standard execution if the import path is not handled carefully.
2.  **Missing `main()` Entry Point**: The absence of a standard `main()` function exacerbates how Click infers the `prog_name` in different environments.
3.  **Ambiguous `prog_name`**: Because the CLI group is not correctly invoked via a standard entry point (`main`), Click defaults to `sys.argv[0]`, which in many testing or indirect-invocation scenarios defaults to `-c` if the module was not properly identified as the entry point executable.
