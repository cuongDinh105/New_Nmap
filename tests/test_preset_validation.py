import pytest
from nmap_unleashed.core.preset_manager import PresetManager


def test_preset_validation_empty_name() -> None:
    manager = PresetManager()
    with pytest.raises(ValueError, match="Preset name cannot be empty"):
        manager.validate_preset("", ["-sV"])


def test_preset_validation_reserved_name() -> None:
    manager = PresetManager()
    with pytest.raises(ValueError, match="Preset name 'fast' is reserved"):
        manager.validate_preset("fast", ["-sV"])


def test_preset_validation_empty_args() -> None:
    manager = PresetManager()
    with pytest.raises(ValueError, match="Preset arguments cannot be empty"):
        manager.validate_preset("my-preset", [])


def test_preset_validation_invalid_args() -> None:
    manager = PresetManager()
    with pytest.raises(ValueError, match="All arguments must be strings"):
        manager.validate_preset("my-preset", ["-sV", 123])  # type: ignore
