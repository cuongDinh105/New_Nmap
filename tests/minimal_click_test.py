from nmap_unleashed.cli import nu
from click.testing import CliRunner
from typing import Tuple

def test_minimal():
    runner = CliRunner()
    result = runner.invoke(nu, ["1.1.1.1"], obj={"TESTING": True})
    print(f"\nExit Code: {result.exit_code}")
    print(f"Output: {result.output}")
    # Since we don't have a real scanner in this test, it will probably fail to find targets or similar,
    # but the 'scan' command is removed.
    assert result.exit_code == 0

if __name__ == "__main__":
    test_minimal()
