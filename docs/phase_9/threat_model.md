# Threat Model

## TM-001: Tor service unavailable
- **Risk**: Scan might occur over plaintext without anonymity.
- **Decision**: **Fail Closed**. If Tor is required and unavailable, all scan jobs must be blocked.

## TM-002: Proxychains missing
- **Risk**: Inability to wrap Nmap processes.
- **Decision**: Block scan and alert user.

## TM-003: Tor installed but stopped
- **Risk**: Attempting scan without established circuit.
- **Decision**: `TorManager` must attempt `ensure_running()` prior to any scan.

## TM-004: DNS leakage
- **Risk**: Nmap or system processes perform DNS lookups outside the Tor circuit.
- **Decision**: Enforce `proxy_dns` in proxychains config; use IP targets only.

## TM-005: Unsupported scan type
- **Risk**: Scanning techniques that reveal true IP (e.g., `-sU`, `-O`).
- **Decision**: Enforce **Safe Mode Policy**. Block dangerous flags.

## TM-006: Privilege escalation
- **Risk**: Proxychains often requires elevated privileges to wrap processes.
- **Decision**: Audit usage; minimize reliance on `sudo` within wrapper.
