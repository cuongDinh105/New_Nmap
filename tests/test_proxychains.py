from typing import Any
import pytest
from unittest.mock import patch
from nmap_unleashed.anonymizer.proxychains import ProxychainsWrapper
from nmap_unleashed.anonymizer.exceptions import ProxychainsError

@patch("subprocess.run")
def test_proxychains_run(mock_run: Any) -> None:
    mock_run.return_value.stdout = "output"
    ProxychainsWrapper.run(["nmap", "scanme.nmap.org"])
    mock_run.assert_called_with(["proxychains", "nmap", "scanme.nmap.org"], capture_output=True, text=True, check=True)

@patch("subprocess.run")
def test_proxychains_fail(mock_run: Any) -> None:
    from subprocess import CalledProcessError
    mock_run.side_effect = CalledProcessError(1, "cmd", stderr="error")
    with pytest.raises(ProxychainsError):
        ProxychainsWrapper.run(["nmap"])
