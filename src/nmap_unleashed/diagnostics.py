import os
import shutil
import pathlib
from typing import Dict, Tuple

def check_nmap() -> Tuple[bool, str]:
    if shutil.which("nmap"):
        return True, "Nmap is installed and accessible."
    return False, "Nmap is not installed or not in PATH."

def check_proxychains() -> Tuple[bool, str]:
    if shutil.which("proxychains"):
        return True, "Proxychains is installed and accessible."
    return False, "Proxychains is not installed or not in PATH (required for --tor)."

def check_privileges() -> Tuple[bool, str]:
    if os.geteuid() == 0:
        return True, "Running with root privileges."
    return False, "Not running with root privileges (some Nmap features may fail)."

def check_directories() -> Dict[str, Tuple[bool, str]]:
    results = {}
    for d in ["logs", "state", "reports"]:
        path = pathlib.Path(d)
        if path.exists() and os.access(path, os.W_OK):
            results[d] = (True, f"Directory '{d}' exists and is writable.")
        elif not path.exists():
            results[d] = (False, f"Directory '{d}' does not exist.")
        else:
            results[d] = (False, f"Directory '{d}' is not writable.")
    return results

def run_diagnostics() -> Dict[str, Tuple[bool, str]]:
    results = {
        "Nmap": check_nmap(),
        "Proxychains": check_proxychains(),
        "Root Privileges": check_privileges(),
    }
    results.update(check_directories())
    return results
