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
    result = runner.invoke(nu, ["127.0.0.1"], obj={"TESTING": True}, prog_name="nu")

    
    assert result.exit_code == 0
    mock_scanner.enqueue.assert_called_once()
    mock_scanner.start.assert_called_once()

@patch("nmap_unleashed.cli.ReportMerger")
def test_cli_merge_integration(mock_merger_cls: MagicMock, tmp_path) -> None:
    f1 = tmp_path / "scan1.xml"
    f1.write_text("<nmaprun></nmaprun>")
    runner = CliRunner()
    
    mock_merger = mock_merger_cls.return_value
    mock_merger.merge_files.return_value.success = True
    
    result = runner.invoke(nu, ["--merge", str(f1), "--merge-output", str(tmp_path / "out")], prog_name="nu")
    
    assert result.exit_code == 0
    mock_merger.merge_files.assert_called_once()
