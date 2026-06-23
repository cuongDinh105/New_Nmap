# Failure Recovery

## Scenarios
- **Tor Service Failure**: Attempt restart, then fail scan job.
- **Circuit Failure**: Reset circuit via ControlPort, or fail job if retry limit reached.
- **Proxychains Failure**: Fail job, alert user.
