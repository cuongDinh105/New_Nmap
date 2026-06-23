from unittest.mock import patch, MagicMock
from nmap_unleashed.cli import nu
from click.testing import CliRunner

@patch("nmap_unleashed.cli.TorManager")
@patch("nmap_unleashed.cli.validate_target")
def test_cli_tor_enabled(mock_validate: MagicMock, mock_tor: MagicMock) -> None:
    runner = CliRunner()
    # Mock verify_exit_node to succeed
    mock_tor_instance = MagicMock()
    mock_tor.return_value = mock_tor_instance
    
    # We can't run a full scan without nmap, so just test the cli flow.
    # We might need to mock scanner too.
    with runner.isolated_filesystem():
        # This will fail at nmap check, but we can bypass it if needed or mock check_nmap
        with patch("nmap_unleashed.cli.check_nmap", return_value=True):
            with patch("nmap_unleashed.cli.Scanner"):
                result = runner.invoke(nu, ["--tor", "1.1.1.1"])
                
    assert result.exit_code == 0
    mock_tor_instance.verify_exit_node.assert_called_once()
