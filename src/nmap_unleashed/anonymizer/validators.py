import re
from typing import List

def is_ip(target: str) -> bool:
    """Check if target is an IP address."""
    # Simplified IP check
    pattern = r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$"
    return re.match(pattern, target) is not None

def validate_target(target: str, anonymization_enabled: bool) -> bool:
    """Validate target based on anonymization settings."""
    if anonymization_enabled and not is_ip(target):
        # We must not resolve it locally.
        # This validator should be used *before* any scan that would trigger resolution.
        return False
    return True

def validate_safe_mode(args: List[str]) -> bool:
    """Blocks dangerous Nmap flags."""
    prohibited = {"-A", "-O", "-sU"}
    for arg in args:
        if arg in prohibited:
            return False
    return True
