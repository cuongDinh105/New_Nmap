from typing import Generator
import pytest
from pathlib import Path
from unittest.mock import patch
from nmap_unleashed.core.preset_manager import PresetManager
from nmap_unleashed.core.preset_models import PresetSource


@pytest.fixture
def clean_presets(tmp_path: Path) -> Generator[None, None, None]:
    # Mocking the PRESETS_FILE
    with patch(
        "nmap_unleashed.core.preset_manager.PRESETS_FILE", tmp_path / "presets.json"
    ):
        yield


def test_list_presets() -> None:
    manager = PresetManager()
    presets = manager.list_presets()
    assert len(presets) >= 6  # At least the built-ins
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
