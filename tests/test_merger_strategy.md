# Merger Strategy Testing

## Unit Test Scope
- `xml_parser.py`: Verify streaming behavior, error handling for corrupted XML.
- `normalization.py`: Verify mapping from varied XML nodes to `MergedHost` model.
- `merger.py`: Verify latest-timestamp-wins logic.
- `generators.py`: Verify XML/HTML serialization.

## Integration Test Scope
- `nu merge` CLI command integration with multiple files.
- End-to-end processing of diverse input scenarios.

## Stress/Performance Test Scope
- Generate dummy XML files simulating 1,000 to 10,000 hosts.
- Validate memory usage (< 20MB) and CPU usage (< 2%).
