from click.testing import CliRunner
from nmap_unleashed.cli import nu

# Test helper to simulate Nmap not found
def test_cli_nmap_not_found():
    runner = CliRunner()
    # The CLI now exits if nmap is missing for 'scan'
    # We can mock shutil.which by patching in cli.py during test
    from unittest.mock import patch
    with patch("nmap_unleashed.cli.check_nmap", return_value=False):
        result = runner.invoke(nu, ["127.0.0.1"])
        assert result.exit_code == 1
        assert "Error: Nmap not found." in result.output
