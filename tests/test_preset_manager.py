import pytest
from pathlib import Path
from unittest.mock import patch, mock_open
from nmap_unleashed.core.preset_manager import PresetManager
from nmap_unleashed.core.preset_models import PresetSource


from typing import Generator


@pytest.fixture
def clean_presets(tmp_path: Path) -> Generator[None, None, None]:
    with patch(
        "nmap_unleashed.core.preset_manager.PRESETS_FILE", tmp_path / "presets.json"
    ):
        yield


def test_list_presets() -> None:
    manager = PresetManager()
    presets = manager.list_presets()
    assert len(presets) >= 6
    assert any(p.name == "fast" for p in presets)


def test_create_and_delete_user_preset(tmp_path: Path) -> None:
    with patch(
        "nmap_unleashed.core.preset_manager.PRESETS_FILE", tmp_path / "presets.json"
    ):
        manager = PresetManager()
        manager.create_preset("test-preset", ["-sS", "-v"])

        p = manager.get_preset("test-preset")
        assert p is not None
        assert p.source == PresetSource.USER

        manager.delete_preset("test-preset")
        assert manager.get_preset("test-preset") is None


def test_delete_builtin_fails(tmp_path: Path) -> None:
    with patch(
        "nmap_unleashed.core.preset_manager.PRESETS_FILE", tmp_path / "presets.json"
    ):
        manager = PresetManager()
        with pytest.raises(ValueError, match="Cannot delete built-in preset"):
            manager.delete_preset("fast")


def test_create_duplicate_fails(tmp_path: Path) -> None:
    with patch(
        "nmap_unleashed.core.preset_manager.PRESETS_FILE", tmp_path / "presets.json"
    ):
        manager = PresetManager()
        manager.create_preset("test", ["-v"])
        with pytest.raises(ValueError, match="already exists"):
            manager.create_preset("test", ["-v"])


def test_preset_manager_load_corrupt(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    preset_file.write_text("{ corrupt }")

    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        assert len(manager.user_presets) == 0
        assert preset_file.with_suffix(".corrupt").exists()


def test_preset_manager_load_invalid_type(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    preset_file.write_text("[]")  # Should be dict

    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        assert len(manager.user_presets) == 0


def test_preset_manager_save_error(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        # Mock open to raise OSError during save
        with patch("builtins.open", mock_open()) as mocked_file:
            mocked_file.side_effect = OSError("Permission denied")
            with pytest.raises(OSError):
                manager.create_preset("test", ["-v"])
