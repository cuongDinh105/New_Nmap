import json
from pathlib import Path
from unittest.mock import patch
from nmap_unleashed.core.preset_manager import PresetManager


# Test _load_user_presets error handling
def test_load_user_presets_malformed_json(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    preset_file.write_text("{malformed")

    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        # Verify it didn't crash and user_presets is empty
        assert manager.user_presets == {}
        # Verify corrupt file renamed
        assert preset_file.with_suffix(".corrupt").exists()


def test_load_user_presets_invalid_structure(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    preset_file.write_text("[]")  # Expected dict

    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        assert manager.user_presets == {}
        assert preset_file.with_suffix(".corrupt").exists()


def test_load_user_presets_invalid_args(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    preset_file.write_text(json.dumps({"test": "not-a-list"}))

    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        assert manager.user_presets == {}
        assert preset_file.with_suffix(".corrupt").exists()


# Test import_presets replace logic
def test_load_user_presets_io_error(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"

    with (
        patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file),
        patch("builtins.open", side_effect=IOError("Permission denied")),
    ):
        manager = PresetManager()
        assert manager.user_presets == {}


def test_load_user_presets_missing_file(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        assert manager.user_presets == {}


def test_import_presets_replace_false_new(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    import_file = tmp_path / "import.json"
    
    with open(import_file, "w") as f:
        json.dump({"new-preset": ["-sS"]}, f)
    
    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        manager.import_presets(import_file, replace=False)
        assert manager.get_preset("new-preset") is not None

def test_import_presets_logger(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    import_file = tmp_path / "import.json"
    
    with open(import_file, "w") as f:
        json.dump({"new-preset": ["-sS"]}, f)
    
    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file), \
         patch("nmap_unleashed.core.preset_manager.logger.info") as mock_logger:
        manager = PresetManager()
        manager.import_presets(import_file)
        mock_logger.assert_called_with("Imported 1 presets.")


def test_delete_preset_success(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        manager.create_preset("test-preset", ["-sS"])
        manager.delete_preset("test-preset")
        assert manager.get_preset("test-preset") is None
