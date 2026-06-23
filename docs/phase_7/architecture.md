# Phase 7: Architecture Design (Final)

## Pipeline Overview
The report merger follows a streaming pipeline to ensure memory efficiency with large datasets.

```mermaid
graph TD
    A[Input XMLs] --> B[lxml.iterparse Pipeline]
    B --> C[Normalization Layer]
    C --> D[Merging Logic (ADR-001)]
    D --> E[Merged State Model]
    E --> F[XML/HTML Report Generator]
```

## Technology Choice: lxml
- **Decision**: `lxml` (via `lxml.etree`).
- **Justification**: Provides event-driven `iterparse`, crucial for memory-efficient processing of thousands of hosts.

## Pipeline Steps
1.  **Validation**: Hybrid validation (ADR-002). Skip/log malformed files.
2.  **Normalization**: Map host data (IP, ports, services) into `MergedHost` model.
3.  **Merge**: Aggregate `MergedHost` records by IP using "Latest Wins" strategy.
4.  **Generation**:
    - XML: Serialized from merged model.
    - HTML: Generated using Jinja2 templates.

## Data Model
- `MergedHost`: Stores IP, list of ports, service information, scan times.
- `MergedScan`: Collection of `MergedHost` objects with global statistics.
