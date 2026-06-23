# Review: Phase 7 Architecture

## Findings
- **Architecture**: The proposed streaming pipeline using `lxml.iterparse` is sound and directly addresses memory concerns. The data model (`MergedHost`, `MergedScan`) is clean.
- **Testability**: The test strategy correctly identifies the need for isolated components and stress testing.
- **Scalability**: The choice of `lxml` is the correct approach for 10k host scenarios.
- **Failure Handling**: Granular error handling for input files is well-thought-out.

## Risks
- **Data Inconsistency**: The handoff mentions ambiguity on merging service metadata (e.g., conflicting service versions). This needs a strictly defined strategy (e.g., "latest timestamp takes precedence" or "most detailed record takes precedence").
- **Schema Permissiveness**: The handoff correctly identifies this as an open question. I recommend a permissive approach with schema warnings rather than strict validation, which might fail on legitimate but slightly varied Nmap XML outputs.
- **Merge Logic**: Duplicate handling is mentioned but not detailed.

## Recommendations
- **Define Merge Strategy**: Clearly document the business logic for merging conflicting metadata in the implementation plan.
- **Schema Strategy**: Proceed with a permissive XML parsing strategy with logging for non-compliant structure.
- **Performance**: Ensure the "Merged state model" is also memory-efficient. If the resulting dictionary is too large, consider a streaming output for the final report.

## Quality Gate

| Category | Rating | Notes |
| :--- | :--- | :--- |
| Architecture | PASS | Streaming approach is appropriate. |
| Testability | PASS | Test plan covers unit, integration, stress. |
| Scalability | PASS | lxml streaming satisfies performance targets. |
| Maintainability | PASS | Separation of concerns (normalize, merge, gen). |
| Security | PASS | Standard XML processing risks managed. |
| Coverage Readiness | CONCERNS | Need to ensure high coverage of normalization edge cases. |

## Final Decision
APPROVED WITH CHANGES

- **Change Required**: Formally resolve the "Open Questions" from the handoff in `docs/phase_7/architecture.md` (specifically merge strategy and schema permissiveness) before commencing implementation.
