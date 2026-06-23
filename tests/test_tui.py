import pytest
from nmap_unleashed.ui.dashboard import DashboardApp

# Ensure we can import DashboardApp
def test_dashboard_import():
    assert DashboardApp is not None

def test_dashboard_initialization():
    # Test initialization with None scanner
    app = DashboardApp(scanner=None)
    assert app is not None

@pytest.mark.asyncio
async def test_dashboard_headless():
    # Test running in headless mode for a brief moment to ensure it loads
    app = DashboardApp(scanner=None)
    async with app.run_test(headless=True) as pilot:
        # Just check that it starts and is mounted
        assert app.is_running
        await pilot.pause()
