from textual.app import App, ComposeResult
from textual.containers import Container, Vertical
from textual.widgets import Header, Footer, Static, ProgressBar
from nmap_unleashed.core.scanner import Scanner
from nmap_unleashed.ui.dashboard_controller import DashboardController
from nmap_unleashed.logger import logger
from textual.widget import MountError
import asyncio


class DashboardApp(App[None]):
    """A Textual application for displaying scan progress."""

    CSS = """
    Screen {
        layout: vertical;
    }
    #job-list {
        height: 1fr;
        border: solid green;
    }
    """

    def __init__(self, scanner: Scanner):
        super().__init__()
        self.scanner = scanner
        self.controller = DashboardController(scanner)

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Static("Nmap Unleashed Dashboard", id="title"),
            ProgressBar(id="progress-bar", show_eta=True),
            Vertical(id="job-list"),
            id="main-container",
        )
        yield Footer()

    async def on_mount(self) -> None:
        self.update_timer = self.set_interval(1.0, self.update_dashboard_task)
        # Start scanner in a separate thread
        await asyncio.to_thread(self.scanner.start)
        self.exit()

    def update_dashboard_task(self) -> None:
        self.run_worker(self.update_dashboard(), name="update_dashboard")

    async def update_dashboard(self) -> None:
        state = self.controller.get_state()

        try:
            job_list = self.query_one("#job-list", Vertical)
        except Exception:
            return

        job_list.remove_children()

        for job_str in state.running_jobs:
            try:
                job_list.mount(Static(job_str))
            except MountError as e:
                logger.error(f"Failed to mount running job widget: {e}")
        for job_str in state.queued_jobs:
            try:
                job_list.mount(Static(job_str))
            except MountError as e:
                logger.error(f"Failed to mount queued job widget: {e}")

        if state.total_jobs > 0:
            try:
                progress = self.query_one("#progress-bar", ProgressBar)
                progress.total = state.total_jobs
                progress.progress = state.progress
            except Exception as e:
                logger.error(f"Failed to update progress bar: {e}")
