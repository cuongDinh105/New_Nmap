# Final Phase 7 Architecture Review

## Architecture Findings
- **Data Model**: The `MergedHost` and `MergedScan` data models are well-defined for the task.
- **Parser Design**: The streaming approach (`lxml.iterparse`) is correctly identified to manage memory overhead for 10k hosts.
- **Normalization Layer**: Well-defined mapping to unify Nmap inputs.
- **Merge Engine**: Logic defined in ADR-001 (Latest wins) is clear and deterministic.
- **XML Output Generator**: Necessary for unifying XML outputs.
- **HTML Generator**: Jinja2 is a solid choice.
- **CLI Integration Plan**: Integration as `nu merge` is consistent with existing CLI patterns.
- **State Management**: The state model for the merge operation remains in-memory, which is acceptable if total hosts <= 10k, but worth monitoring.
- **Logging & Error Recovery**: Strategy for malformed/corrupt XML is sound.

## ADR Verification
- **ADR-001 (Merge Strategy)**: Defined as "Latest wins". Robust and deterministic. Handles host/port/service duplication by prioritizing the most recent `finished` timestamp.
- **ADR-002 (XML Validation)**: Defined as "Hybrid". Robust; skips malformed files while being permissive to unknown extensions (future-proofing).

## Security Findings
- **XML Parsing**: Ensure `lxml.etree.iterparse` is configured with `resolve_entities=False` to mitigate XXE injection risks during parser setup.
- **HTML Generation**: Ensure Jinja2 templates escape user-provided Nmap metadata to prevent XSS in the generated HTML reports.

## Performance Findings
- The streaming pipeline approach (`lxml.iterparse`) is essential for scalability.
- Memory growth should be linear with host count, not file count, provided the model is memory-efficient.

## Testability Findings
- Architecture supports unit, integration, stress, and corruption testing.
- The use of temporary files and pytest is consistent with current project standards.

## Remaining Risks
- **Metadata Inconsistency**: While "latest wins" is deterministic, it might lose information if different scans have different services on the same port, or partially filled metadata.
- **HTML Report Complexity**: As the number of hosts grows to 10k, the HTML template might become slow to render. Pre-processing the Jinja2 template is a good mitigation.

## Quality Gate Result
PASS

## Final Decision
APPROVED

"Phase 7.1 Implementation Authorized"

### Implementation Constraints
1. **Security**: Mandatory configuration of `lxml` parser with `resolve_entities=False`.
2. **Security**: Mandatory auto-escaping of all Nmap input data within Jinja2 templates for HTML report generation.
3. **Performance**: Must demonstrate memory usage <20MB for 1k host input scenario during implementation validation.
4. **Coverage**: Must achieve >=95% unit test coverage for the merge and normalization logic.
