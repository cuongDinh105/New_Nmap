from dataclasses import dataclass
from enum import Enum
from datetime import datetime
from typing import List


class PresetSource(Enum):
    BUILTIN = "BUILTIN"
    USER = "USER"


@dataclass
class Preset:
    name: str
    arguments: List[str]
    source: PresetSource = PresetSource.USER
    created_at: datetime = datetime.now()
