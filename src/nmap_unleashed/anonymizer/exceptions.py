class AnonymizerError(Exception):
    """Base class for anonymizer exceptions."""
    pass

class TorVerificationError(AnonymizerError):
    """Raised when Tor exit node verification fails."""
    pass

class ProxychainsError(AnonymizerError):
    """Raised when proxychains execution fails."""
    pass
