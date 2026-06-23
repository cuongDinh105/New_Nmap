from click.testing import CliRunner
from nmap_unleashed.cli import nu
from unittest.mock import patch

def test_final_cli_validation():
    runner = CliRunner()
    
    # 1. Regression test
    with patch("nmap_unleashed.cli.check_nmap", return_value=True):
        result = runner.invoke(nu, ["1.1.1.1"], obj={"TESTING": True})
    assert result.exit_code == 0

    # 5. Validation behavior (no target)
    with patch("nmap_unleashed.cli.check_nmap", return_value=True):
        result_no_target = runner.invoke(nu, [], obj={"TESTING": True}, prog_name="nu")
    assert result_no_target.exit_code == 0
    assert "Usage: nu" in result_no_target.output
