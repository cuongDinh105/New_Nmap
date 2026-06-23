# Proxychains Wrapper Design

## Responsibilities
- **Validation**: Check `proxychains` installation and configuration (`/etc/proxychains.conf`).
- **Configuration**: Ensure `proxy_dns` is enabled, `socks5` is pointing to Tor (127.0.0.1:9050), and quiet mode is active.
- **Execution Wrapping**: Prepend `proxychains4` to Nmap commands.

## Interface
```python
class ProxychainsWrapper:
    def validate_config(self) -> bool: ...
    def repair_config(self) -> None: ...
    def wrap_command(self, cmd: List[str]) -> List[str]: ...
```
