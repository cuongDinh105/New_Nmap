# Phase 7 Architecture Handoff

## Architecture Summary
The Report Merger will implement a memory-efficient XML aggregation pipeline using `lxml.iterparse` to combine multiple Nmap XML reports into a single unified report.
- **Normalization Layer**: Ensures consistent data structure from varying Nmap XML versions.
- **Merge Logic**: Accumulates host/port data into a central model.
- **Output**: XML serialization and Jinja2-based HTML generation.

## Risks
- Memory exhaustion with extremely large XML inputs (mitigated by streaming).
- Data inconsistency from merged XML files.

## Open Questions
- Is strict schema validation required, or should we be permissive with Nmap XML formats?
- Should we merge service metadata (e.g., service version) based on latest timestamp, or combine them?

## Recommended Implementation Order
1. Define data models (`MergedScan`, `MergedHost`).
2. Implement XML streaming parser and normalization.
3. Implement core merge logic.
4. Implement XML/HTML generators.
5. Integrate with CLI and add tests.

Requesting architecture review and approval to proceed with Phase 7 implementation.
