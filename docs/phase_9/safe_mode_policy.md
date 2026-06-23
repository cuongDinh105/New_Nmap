# Safe Mode Policy

When `--tor` or `--anonymous` is enabled:

| Option | Action | Notes |
| :--- | :--- | :--- |
| `-sS` | Allowed | |
| `-sV` | Allowed | |
| `-T2` | Allowed | |
| `-sU` | Blocked | UDP causes DNS leaks. |
| `-A` | Blocked | Includes O/S detection & version scanning. |
| `-O` | Blocked | Fingerprinting is dangerous. |
| `-T5` | Warning | Too fast for Tor circuits. |
| Aggressive NSE | Blocked | Risk of revealing real IP. |
