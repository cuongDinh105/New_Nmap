import pytest
from nmap_unleashed.logging_system import manager

@pytest.fixture(autouse=True)
def reset_logging():
    yield
    m = manager.get_logging_manager()
    m.stop()
    manager._logging_manager = None
