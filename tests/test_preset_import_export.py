import pytest
import json
from pathlib import Path
from unittest.mock import patch
from nmap_unleashed.core.preset_manager import PresetManager


def test_import_export_presets(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    import_file = tmp_path / "import.json"

    # Create valid import file
    with open(import_file, "w") as f:
        json.dump({"test-import": ["-sS"]}, f)

    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()

        # Test Import
        manager.import_presets(import_file)
        assert manager.get_preset("test-import") is not None

        # Test Export
        export_file = tmp_path / "export.json"
        manager.export_presets(export_file)

        with open(export_file, "r") as f:
            exported_data = json.load(f)
            assert "test-import" in exported_data
            assert exported_data["test-import"] == ["-sS"]


def test_import_invalid_json(tmp_path: Path) -> None:
    import_file = tmp_path / "invalid.json"
    import_file.write_text("invalid json")

    with patch(
        "nmap_unleashed.core.preset_manager.PRESETS_FILE", tmp_path / "presets.json"
    ):
        manager = PresetManager()
        with pytest.raises(Exception):  # JSONDecodeError
            manager.import_presets(import_file)
