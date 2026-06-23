import ipaddress
import re
from pathlib import Path
from nmap_unleashed.logger import logger


class TargetLoader:
    """Handles loading, validation, and expansion of scan targets."""

    @staticmethod
    def is_valid_ip(ip: str) -> bool:
        """Checks if a string is a valid IP address."""
        try:
            ipaddress.ip_address(ip)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_cidr(cidr: str) -> bool:
        """Checks if a string is a valid CIDR notation."""
        if "/" not in cidr:
            return False
        try:
            ipaddress.ip_network(cidr, strict=False)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_domain(domain: str) -> bool:
        """Checks if a string is a valid domain name (simple regex)."""
        domain_regex = (
            r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$"
        )
        return re.match(domain_regex, domain) is not None

    def is_any_target(self, target: str) -> bool:
        """Checks if a string is any valid target type."""
        return (
            self.is_valid_ip(target)
            or self.is_valid_cidr(target)
            or self.is_valid_domain(target)
            or Path(target).is_file()
        )

    def expand_targets(self, targets: list[str]) -> list[str]:
        """Expands a list of target strings (IPs, CIDRs, domains, or files) into individual targets."""
        expanded: set[str] = set()

        for target in targets:
            target = target.strip()
            if not target:
                continue

            # Case 1: File
            if Path(target).is_file():
                logger.info(f"Loading targets from file: {target}")
                with open(target, "r") as f:
                    file_targets = [line.strip() for line in f if line.strip()]
                    expanded.update(self.expand_targets(file_targets))
                continue

            # Case 2: CIDR
            if "/" in target and self.is_valid_cidr(target):
                network = ipaddress.ip_network(target, strict=False)
                expanded.update(str(ip) for ip in network.hosts())
                # Handle /32 specifically as network.hosts() might be empty or exclude it
                if network.prefixlen == 32:
                    expanded.add(str(network.network_address))
                continue

            # Case 3: IP or Domain
            if self.is_valid_ip(target) or self.is_valid_domain(target):
                expanded.add(target)
                continue

            logger.warning(f"Invalid target skipped: {target}")

        return sorted(list(expanded))
