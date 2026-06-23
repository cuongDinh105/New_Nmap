import json
import os
from pathlib import Path
from typing import List, Dict, Optional
from nmap_unleashed.core.preset_models import Preset, PresetSource
from nmap_unleashed.core.presets import BUILTIN_PRESETS
from nmap_unleashed.logger import logger

PRESETS_DIR = Path.home() / ".config" / "nu"
PRESETS_FILE = PRESETS_DIR / "presets.json"
RESERVED_NAMES = {p.name for p in BUILTIN_PRESETS}


class PresetManager:
    def __init__(self) -> None:
        self.user_presets: Dict[str, Preset] = {}
        self._load_user_presets()

    def _load_user_presets(self) -> None:
        if not PRESETS_FILE.exists():
            return

        try:
            with open(PRESETS_FILE, "r") as f:
                data = json.load(f)
                if not isinstance(data, dict):
                    raise ValueError("Malformed preset file.")

                for name, args in data.items():
                    if not isinstance(args, list) or not all(
                        isinstance(a, str) for a in args
                    ):
                        raise ValueError(f"Invalid arguments for preset '{name}'.")
                    self.user_presets[name] = Preset(
                        name=name, arguments=args, source=PresetSource.USER
                    )
        except (json.JSONDecodeError, IOError, ValueError) as e:
            logger.error(f"Failed to load user presets, attempting recovery: {e}")
            # Recovery: Rename corrupt file
            if PRESETS_FILE.exists():
                PRESETS_FILE.rename(PRESETS_FILE.with_suffix(".corrupt"))
            self.user_presets = {}

    def _save_user_presets(self) -> None:
        PRESETS_DIR.mkdir(parents=True, exist_ok=True)
        data = {name: p.arguments for name, p in self.user_presets.items()}

        temp_file = PRESETS_FILE.with_suffix(".tmp")
        with open(temp_file, "w") as f:
            json.dump(data, f, indent=4)

        os.replace(temp_file, PRESETS_FILE)

    def validate_preset(self, name: str, arguments: List[str]) -> None:
        if not name or not name.strip():
            raise ValueError("Preset name cannot be empty.")
        if name in RESERVED_NAMES:
            raise ValueError(f"Preset name '{name}' is reserved.")
        if not arguments:
            raise ValueError("Preset arguments cannot be empty.")
        if not all(isinstance(a, str) for a in arguments):
            raise ValueError("All arguments must be strings.")

    def create_preset(self, name: str, arguments: List[str]) -> None:
        if self.get_preset(name):
            raise ValueError(f"Preset '{name}' already exists.")

        self.validate_preset(name, arguments)
        self.user_presets[name] = Preset(name=name, arguments=arguments)
        self._save_user_presets()
        logger.info(f"Preset '{name}' created.")

    def delete_preset(self, name: str) -> None:
        if name in RESERVED_NAMES:
            raise ValueError(f"Cannot delete built-in preset '{name}'.")

        if name not in self.user_presets:
            raise ValueError(f"Preset '{name}' not found.")

        del self.user_presets[name]
        self._save_user_presets()
        logger.info(f"Preset '{name}' deleted.")

    def list_presets(self) -> List[Preset]:
        return BUILTIN_PRESETS + list(self.user_presets.values())

    def get_preset(self, name: str) -> Optional[Preset]:
        for p in self.list_presets():
            if p.name == name:
                return p
        return None

    def export_presets(self, file_path: Path) -> None:
        data = {name: p.arguments for name, p in self.user_presets.items()}
        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)

    def import_presets(self, file_path: Path, replace: bool = False) -> None:
        with open(file_path, "r") as f:
            data = json.load(f)

        if not isinstance(data, dict):
            raise ValueError("Malformed preset file.")

        new_presets = {}
        for name, args in data.items():
            self.validate_preset(name, args)
            if not replace and name in self.user_presets:
                raise ValueError(f"Preset '{name}' already exists.")
            new_presets[name] = Preset(name=name, arguments=args)

        if replace:
            self.user_presets = new_presets
        else:
            self.user_presets.update(new_presets)
        self._save_user_presets()
        logger.info(f"Imported {len(new_presets)} presets.")
