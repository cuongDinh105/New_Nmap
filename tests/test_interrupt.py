from unittest.mock import MagicMock, patch
from click.testing import CliRunner
from nmap_unleashed.cli import nu


@patch("nmap_unleashed.cli.check_nmap")
@patch("nmap_unleashed.cli.Scanner")
def test_ctrl_c_handling(
    mock_scanner_cls: MagicMock, mock_check_nmap: MagicMock
) -> None:
    mock_check_nmap.return_value = True
    mock_scanner = mock_scanner_cls.return_value
    # Simulate KeyboardInterrupt when scanner.start() is called
    mock_scanner.start.side_effect = KeyboardInterrupt()

    runner = CliRunner()
    result = runner.invoke(nu, ["127.0.0.1"], prog_name="nu")

    mock_scanner.stop.assert_called_once()

