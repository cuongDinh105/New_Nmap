import click
from typing import Dict, Any

def run_wizard() -> Dict[str, Any]:
    """Runs interactive setup wizard."""
    click.echo("--- NewScan-Nmap Setup Wizard ---")
    
    target = click.prompt("Enter target(s) (IP/CIDR/Domain/File)")
    threads = click.prompt("Enter number of threads", default=4, type=int)
    preset = click.prompt("Enter preset name (or press Enter to skip)", default="", show_default=False)
    tor = click.confirm("Enable Tor anonymization?", default=False)
    
    config = {
        "targets": target.split(","),
        "threads": threads,
        "preset": preset if preset else None,
        "tor": tor
    }
    
    return config
