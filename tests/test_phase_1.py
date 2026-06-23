from nmap_unleashed.config import Config, load_config
from nmap_unleashed.logger import setup_logger
from pathlib import Path
from click.testing import CliRunner
from nmap_unleashed.cli import nu


def test_config_defaults() -> None:
    config = Config()
    assert config.threads == 4
    assert config.kill_threshold == 30
    assert config.net_warning == 1000
    assert config.tor_enabled is False


def test_logger_setup(tmp_path: Path) -> None:
    log_file = tmp_path / "test.log"
    logger = setup_logger("test_logger", str(log_file))
    logger.info("test message")

    assert log_file.exists()
    with open(log_file, "r") as f:
        assert "test message" in f.read()


def test_cli_help() -> None:
    runner = CliRunner()
    result = runner.invoke(nu, ["--help"])
    assert result.exit_code == 0
    assert "Nmap Unleashed - Multi-process Nmap wrapper." in result.output


def test_cli_no_targets() -> None:
    runner = CliRunner()
    result = runner.invoke(nu, [], prog_name="nu")
    # When no targets are provided, it prints help
    assert "Usage: nu" in result.output


def test_load_config_file(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text("threads: 8\nkill_threshold: 60")
    config = load_config(config_file)
    assert config.threads == 8
    assert config.kill_threshold == 60


def test_logger_duplicate_setup() -> None:
    from nmap_unleashed.logger import setup_logger

    logger1 = setup_logger("test_dup")
    logger2 = setup_logger("test_dup")
    assert logger1 == logger2
    assert len(logger2.handlers) > 0
