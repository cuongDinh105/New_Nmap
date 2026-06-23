import shutil
import os
import subprocess
from typing import List, Dict

def check_requirements() -> Dict[str, Dict[str, str]]:
    """Checks system requirements."""
    diagnostics = {
        "nmap": {"status": "PASS", "message": "Nmap is installed."},
        "root": {"status": "PASS", "message": "Running with sufficient privileges."},
        "tor": {"status": "PASS", "message": "Tor is installed."}
    }

    # Check Nmap
    if not shutil.which("nmap"):
        diagnostics["nmap"] = {"status": "FAIL", "message": "Nmap not found in PATH."}

    # Check Root/Sudo (Simple check for EUID 0)
    if os.geteuid() != 0:
        diagnostics["root"] = {"status": "WARN", "message": "Not running as root. Some advanced Nmap scans may fail."}

    # Check Tor
    if not shutil.which("tor"):
        diagnostics["tor"] = {"status": "WARN", "message": "Tor not found. Anonymization may not work."}

    return diagnostics

def run_doctor() -> None:
    """Runs diagnostics and prints report."""
    results = check_requirements()
    print("--- NewScan-Nmap Doctor Report ---")
    for component, result in results.items():
        print(f"[{result['status']}] {component.upper()}: {result['message']}")
