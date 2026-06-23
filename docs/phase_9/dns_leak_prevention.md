# DNS Leak Prevention Strategy

## Mechanism
- **Proxychains**: Enforce `proxy_dns` setting in `proxychains.conf`.
- **Target Limitation**: Only permit IP addresses or SOCKS5-resolved hostnames (if proxychains supports it).
- **Validation**: Ensure `/etc/resolv.conf` is not used by Nmap's internal scanning routines.

## Verification
- Run Nmap against a DNS logging listener to detect leaks.
