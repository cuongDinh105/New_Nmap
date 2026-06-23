from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
import yaml


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="NU_")

    threads: int = Field(default=4, ge=1)
    kill_threshold: int = Field(default=30, ge=1)  # in minutes
    net_warning: int = Field(default=1000, ge=0)  # in KB/s
    tor_enabled: bool = False
    preset: str | None = None
    output_dir: Path = Field(default=Path("reports"))
    log_dir: Path = Field(default=Path("logs"))


def load_config(config_path: Path | None = None) -> Config:
    if config_path and config_path.exists():
        with open(config_path, "r") as f:
            data = yaml.safe_load(f)
            return Config(**data)
    return Config()


DEFAULT_CONFIG = load_config()
