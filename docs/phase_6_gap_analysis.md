# Gap Analysis: Preset System (Phase 6.1)

## Implemented Requirements (Phase 6)
- Preset models (`Preset`, `PresetSource`).
- Preset definitions (built-in).
- `PresetManager` (initial CRUD).
- CLI integration (`preset list`, `create`, `delete`, `scan --preset`).
- Precedence logic (`user_args` override `preset_args`).

## Missing Requirements
- **Import Functionality**: `PresetManager.import_presets()` (merge/replace modes).
- **Export Functionality**: `PresetManager.export_presets()` (user presets only).
- **Validation Hardening**: `validate_preset()` logic is too basic.
- **Error Handling/Recovery**: No automatic recovery from corrupt preset files.
- **Dedicated Tests**:
    - `tests/test_preset_manager.py` (CRUD)
    - `tests/test_preset_validation.py`
    - `tests/test_preset_import_export.py`
    - `tests/test_preset_cli.py`
- **Coverage**: Need to reach >= 95%.

## Functional Requirements Plan
1. Refactor `PresetManager` to include `import_presets`, `export_presets`, and `validate_preset`.
2. Implement atomic write and file recovery logic.
3. Update `cli.py` to support `nu preset import` and `nu preset export`.
4. Restructure tests into dedicated suites and expand coverage.
