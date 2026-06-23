# Architecture Decision Record (ADR-001)

## Metadata Merge Strategy
- **Selected**: A. Latest wins.
- **Justification**: To prevent report bloat, only the most recent observation for a given host/port pair (based on scan finish time) will be retained in the final merged report. This ensures clarity while maintaining accuracy for current status.
- **Behavior**: When merging host records from multiple files, the host record with the most recent `finished` timestamp is retained. If timestamps are identical, the first one encountered is kept.
- **Example**: 
    - File A (scan time 10:00) reports Port 80/tcp open (http).
    - File B (scan time 11:00) reports Port 80/tcp closed.
    - Merged result: Port 80/tcp closed.

---

# Architecture Decision Record (ADR-002)

## XML Schema Validation Strategy
- **Selected**: C. Hybrid.
- **Justification**: Strict validation of the core Nmap XML structure is necessary to ensure the merger functions, but the parser must be permissive regarding unknown tags or Nmap XML extensions to ensure future-proofing.
- **Behavior**:
    - **Malformed XML**: The parser will skip the file and log a critical error.
    - **Missing Required Nodes**: The file will be skipped and logged as an error.
    - **Unknown Tags/Extensions**: These will be ignored during parsing to ensure compatibility with future Nmap versions.
