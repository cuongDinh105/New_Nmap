import pytest
from nmap_unleashed.anonymizer.tor_manager import TorManager

def test_exit_node_proxy_true() -> None:
    # This specifically tests the branch that was missing coverage.
    manager = TorManager()
    with pytest.raises(NotImplementedError):
        manager.get_external_ip(use_proxy=True)
