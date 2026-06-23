# Testing Strategy

## Categories
- **Unit Tests**: TorManager interface, ProxychainsWrapper logic.
- **Integration Tests**: Tor circuit setup, Proxychains integration.
- **Failure Simulation**: Manually stop Tor/Proxychains and observe behavior.
- **DNS Leak Tests**: Monitor traffic for DNS leaks.
- **Safe Mode Tests**: Verify blocking of restricted Nmap flags.
- **Platform Compatibility Tests**: Manual testing on supported platforms.
- **Mocked Tor Tests**: Use mock Tor service for CI environments.
- **CI-Friendly Tests**: Automated testing using lightweight mocks.
