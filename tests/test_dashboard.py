import pytest
from unittest.mock import MagicMock
from nmap_unleashed.dashboard import DashboardApp
from textual.widgets import ProgressBar, Static


@pytest.mark.asyncio
async def test_dashboard_composition() -> None:
    scanner = MagicMock()
    app = DashboardApp(scanner)
    async with app.run_test() as _:
        # Check if components exist
        # Static widget content is set in compose, accessing it for testing
        assert isinstance(app.query_one("#title", Static), Static)
        assert app.query_one("#progress-bar", ProgressBar) is not None
        assert app.query_one("#job-list") is not None
