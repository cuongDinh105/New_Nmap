# Test Matrix for Phase 7 Report Merger

| Scenario | Input Data Type | Expected Behavior |
| :--- | :--- | :--- |
| Valid XML | Standard Nmap | Merged correctly based on latest timestamp. |
| Malformed XML | Corrupt XML | Skip file, log error, continue. |
| Empty XML | 0 hosts | Skip file, log warning, continue. |
| Duplicate Hosts | Different scan times | Retain host data from the most recent scan. |
| Duplicate Ports | Same IP, same host | Accumulate or update based on timestamp. |
| Duplicate Services | Same IP, same port | Latest version metadata persists. |
| Mixed Scan Dates | A (10:00), B (11:00) | Result reflects scan B metadata. |
| Large Dataset | 10,000 hosts | Streaming parser processes within 20MB limit. |
| Partial XML | Missing `ports` | Process host metadata, ports empty. |
| Unsupported Tags | Future Nmap vX | Ignore, no impact on merge. |
| HTML Generation | Merged data | Valid HTML generated via Jinja2. |
