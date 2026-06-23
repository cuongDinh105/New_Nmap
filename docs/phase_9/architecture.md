# Anonymity Architecture

The Nmap Unleashed anonymity subsystem provides a hardened wrapper around Nmap to ensure traffic is routed through Tor using `proxychains`.

## Modules
- `tor_manager.py`: Handles Tor service lifecycle, health checks, and circuit verification.
- `proxychains.py`: Manages Proxychains configuration and command wrapping.
- `safe_mode.py`: Enforces scan restrictions when anonymity mode is active.
- `validators.py`: Validates network configuration (DNS leak prevention).
- `models.py`: Data structures for anonymity configuration and status.
