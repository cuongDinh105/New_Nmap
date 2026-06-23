from nmap_unleashed.anonymizer.tor_manager import TorManager
from nmap_unleashed.anonymizer.exceptions import TorVerificationError
import pytest
from unittest.mock import patch

def test_verify_exit_node_success():
    with patch.object(TorManager, 'get_external_ip', side_effect=['1.1.1.1', '2.2.2.2']):
        manager = TorManager()
        assert manager.verify_exit_node() is True

def test_verify_exit_node_fail():
    with patch.object(TorManager, 'get_external_ip', side_effect=['1.1.1.1', '1.1.1.1']):
        manager = TorManager()
        with pytest.raises(TorVerificationError):
            manager.verify_exit_node()

def test_get_external_ip_not_implemented():
    manager = TorManager()
    with pytest.raises(NotImplementedError):
        manager.get_external_ip(use_proxy=True)
