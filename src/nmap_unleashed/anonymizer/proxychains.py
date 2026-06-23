import subprocess # nosec
from .exceptions import ProxychainsError

class ProxychainsWrapper:
    @staticmethod
    def run(command: list[str]) -> str:
        """Run command through proxychains."""
        cmd = ["proxychains"] + command
        try:
            # subprocess.run is necessary for executing proxychains.
            # Inputs are controlled by the application.
            result = subprocess.run(cmd, capture_output=True, text=True, check=True) # nosec
            return result.stdout
        except subprocess.CalledProcessError as e:
            raise ProxychainsError(f"Proxychains failed: {e.stderr}")
