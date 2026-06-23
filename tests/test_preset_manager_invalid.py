from pathlib import Path
from unittest.mock import patch
from nmap_unleashed.core.preset_manager import PresetManager
import json


def test_preset_manager_load_invalid_args(tmp_path: Path) -> None:
    preset_file = tmp_path / "presets.json"
    # Preset args must be a list of strings
    preset_file.write_text(json.dumps({"bad-preset": 123}))

    with patch("nmap_unleashed.core.preset_manager.PRESETS_FILE", preset_file):
        manager = PresetManager()
        # Should catch ValueError and empty user_presets
        assert len(manager.user_presets) == 0
        assert preset_file.with_suffix(".corrupt").exists()
