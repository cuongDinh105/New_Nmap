from dataclasses import dataclass

@dataclass
class AnonymizationConfig:
    use_tor: bool = False
    use_proxychains: bool = False
    verify_exit_node: bool = True
