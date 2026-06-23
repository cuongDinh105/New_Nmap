from unittest.mock import MagicMock, patch
from click.testing import CliRunner
from nmap_unleashed.cli import nu

@patch("nmap_unleashed.cli.check_nmap")
@patch("nmap_unleashed.cli.Scanner")
def test_cli_scan_integration(mock_scanner_cls: MagicMock, mock_check_nmap: MagicMock) -> None:
    mock_check_nmap.return_value = True
    runner = CliRunner()
    mock_scanner = mock_scanner_cls.return_value
    mock_scanner.get_completed_jobs.return_value = []
    mock_scanner.get_failed_jobs.return_value = []
    mock_scanner.get_cancelled_jobs.return_value = []

    # Command is targets, then args
    result = runner.invoke(nu, ["127.0.0.1", "--threads", "1"], obj={"TESTING": True}, prog_name="nu")

    
    # Print output
    print(f"Output: {result.output}")
    print(f"Exit Code: {result.exit_code}")

    assert result.exit_code == 0
