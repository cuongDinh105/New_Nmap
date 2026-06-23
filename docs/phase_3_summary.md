# Phase 3 Summary: Scanner Engine

## Overview
Phase 3 implemented the core multi-process scanner engine for Nmap Unleashed. This engine manages a pool of Nmap processes, allowing for concurrent scanning of multiple targets while preserving full Nmap compatibility.

## Deliverables
- `src/nmap_unleashed/core/models.py`: Data models including `ScanJobStatus`.
- `src/nmap_unleashed/core/scan_job.py`: `ScanJob` dataclass for tracking individual scan progress.
- `src/nmap_unleashed/core/process_pool.py`: Low-level process management using `subprocess`.
- `src/nmap_unleashed/core/scanner.py`: High-level engine for job coordination and queue management.
- Integrated `Scanner` into `src/nmap_unleashed/cli.py`.

## Functional Requirements Met
- **FR-01 Native Nmap Compatibility**: 
    - Preserves standard Nmap syntax.
    - Heuristically separates targets from Nmap options to allow parallelization even when flags are mixed.
    - Forwards all unknown arguments directly to the system Nmap.
- **FR-02 Multi Process Scanning**:
    - Uses a `ProcessPool` to execute Nmap processes concurrently.
    - Default threads: 4 (configurable via `--threads`).
    - Tracks queued, running, completed, and failed jobs.

## Architecture
- **Coordination**: The `Scanner` class maintains a job queue and uses the `ProcessPool` to fill available slots.
- **Process Management**: `ProcessPool` uses `subprocess.Popen` for non-blocking execution and captures `stdout`/`stderr` upon completion.
- **Heuristic Argument Parsing**: The CLI combines all unknown arguments and identifies "real" targets using the `TargetLoader` to decide what to parallelize, while keeping flags associated with every job.

## Test Results
- Coverage: 96%
- Unit tests for all components: `Scanner`, `ProcessPool`, `ScanJob`.
- Integration tests for the CLI to Scanner workflow.
- All tests pass, including error conditions (Nmap missing, interrupts).

## Known Limitations
- Heuristic splitting of arguments might misclassify some complex Nmap argument patterns (e.g., if a target name looks like an option value).
- No timeout enforcement yet (planned for Phase 5/6 or via `kill-threshold` in Scanner logic).
- No Tor integration yet (Phase 9).
