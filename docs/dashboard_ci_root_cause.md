# Root Cause Analysis: Dashboard CI Failures

## Failing Test
`tests/test_dashboard.py::test_update_dashboard_logic`

## Exception
`textual.widget.MountError: Can't mount widget(s) before Vertical(id='job-list') is mounted`

## Root Cause
The `update_dashboard` method in `DashboardApp` directly interacts with the Textual DOM by querying (`query_one`) and mounting (`mount`) widgets. When testing this method directly with a `MagicMock` scanner, the `DashboardApp` instance is not fully initialized and mounted in the Textual event loop, causing `query_one` to fail or `mount` to raise a `MountError` because the container widget (`#job-list`) is not yet attached to the application's widget tree.

## Headless Compatibility Issue
The current implementation tightly couples business logic (determining what jobs to display) with UI rendering logic (creating and mounting `Static` widgets). This makes the logic untestable without a functional Textual TUI runtime environment, which is not available in headless CI/CD pipelines.

## Proposed Fix
Refactor the dashboard logic by extracting the data computation (state management and display preparation) into a separate controller/logic class that does not depend on Textual widgets. The UI class will then act as a thin presentation layer that consumes this data and handles widget mounting, allowing the logic to be tested independently in a headless environment.
