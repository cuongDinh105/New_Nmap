from pathlib import Path

LOG_DIR = Path("logs")
APP_LOG = LOG_DIR / "app.log"
ERROR_LOG = LOG_DIR / "error.log"
DASHBOARD_LOG = LOG_DIR / "dashboard.txt"
ROTATION_BYTES = 1 * 1024 * 1024  # 1MB
BACKUP_COUNT = 5
