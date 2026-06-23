# Phase 7 Performance Validation Plan

## Benchmarks
- **100 XML Files**: Baseline latency and memory.
- **1,000 Hosts**: Target memory < 20MB.
- **10,000 Hosts**: Validate memory efficiency of streaming parser and data model.

## Tools
- `pytest-benchmark` or custom `psutil` profiling.
- Time tracking for parsing vs merging vs generation.
