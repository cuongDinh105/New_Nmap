# Phase 7: Testability Notes

## Unit Testing
- Each pipeline stage (XML validation, Normalization, Merging) must be isolated.
- Mock Nmap XML inputs to test different scenarios:
    - Empty file.
    - Invalid XML structure.
    - Duplicate host records.
    - Multiple services on same port.

## Integration Testing
- Create a set of dummy XML files representing 10, 100, and 1000 hosts.
- Verify that the merger pipeline processes them end-to-end.

## Performance/Stress Testing
- Use generated dummy XML files to test memory usage under 10k host scenarios.
- Monitor CPU and RAM to ensure compliance with performance targets (<2% CPU, <20MB RAM overhead).

## Headless Compatibility
- The merger is fundamentally a CLI/background process; ensure tests use `pytest` and `tempfile` to maintain headless CI compatibility.
