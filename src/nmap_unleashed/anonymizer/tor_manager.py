import urllib.request
from .exceptions import TorVerificationError

class TorManager:
    def __init__(self, proxy_host: str = "127.0.0.1", proxy_port: int = 9050) -> None:
        self.proxy_host = proxy_host
        self.proxy_port = proxy_port

    def get_external_ip(self, use_proxy: bool = False) -> str:
        """Fetch external IP."""
        url = "http://icanhazip.com"
        
        if use_proxy:
            # Need to implement proxy routing.
            # Assuming standard libraries don't support SOCKS5 directly.
            # This is where I might need a specific implementation.
            # For now, placeholder for proxy connection logic.
            raise NotImplementedError("Proxy routing needs implementation.")
        
        # urlopen is safe here as the url is hardcoded to a trusted IP service.
        with urllib.request.urlopen(url, timeout=10) as response: # nosec
            data = response.read()
            return str(data.decode('utf-8').strip())

    def verify_exit_node(self) -> bool:
        """Mandatory exit node verification."""
        normal_ip = self.get_external_ip(use_proxy=False)
        tor_ip = self.get_external_ip(use_proxy=True)
        
        if normal_ip == tor_ip:
            raise TorVerificationError(f"Tor verification failed: Normal IP {normal_ip} matches Tor IP {tor_ip}.")
        
        return True
