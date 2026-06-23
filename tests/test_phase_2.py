from nmap_unleashed.target import TargetLoader
from pathlib import Path


def test_is_valid_ip() -> None:
    loader = TargetLoader()
    assert loader.is_valid_ip("192.168.1.1") is True
    assert loader.is_valid_ip("256.256.256.256") is False
    assert loader.is_valid_ip("abc") is False


def test_is_valid_cidr() -> None:
    loader = TargetLoader()
    assert loader.is_valid_cidr("192.168.1.0/24") is True
    assert loader.is_valid_cidr("192.168.1.1/32") is True
    assert loader.is_valid_cidr("192.168.1.1") is False


def test_is_valid_domain() -> None:
    loader = TargetLoader()
    assert loader.is_valid_domain("example.com") is True
    assert loader.is_valid_domain("sub.example.com") is True
    assert loader.is_valid_domain("my-domain.co.uk") is True
    assert loader.is_valid_domain("invalid_domain") is False
    assert loader.is_valid_domain("-invalid") is False


def test_expand_targets_empty() -> None:
    loader = TargetLoader()
    assert loader.expand_targets(["", "  "]) == []


def test_expand_targets_basic() -> None:
    loader = TargetLoader()
    targets = ["192.168.1.1", "example.com"]
    expanded = loader.expand_targets(targets)
    assert "192.168.1.1" in expanded
    assert "example.com" in expanded
    assert len(expanded) == 2


def test_expand_targets_cidr() -> None:
    loader = TargetLoader()
    targets = ["192.168.1.0/30"]  # Hosts: .1, .2
    expanded = loader.expand_targets(targets)
    assert "192.168.1.1" in expanded
    assert "192.168.1.2" in expanded
    assert len(expanded) == 2


def test_expand_targets_file(tmp_path: Path) -> None:
    loader = TargetLoader()
    target_file = tmp_path / "targets.txt"
    target_file.write_text("192.168.1.5\n10.0.0.1/32\ngoogle.com\n")

    expanded = loader.expand_targets([str(target_file)])
    assert "192.168.1.5" in expanded
    assert "10.0.0.1" in expanded
    assert "google.com" in expanded
    assert len(expanded) == 3


def test_expand_targets_invalid() -> None:
    loader = TargetLoader()
    targets = ["!!!invalid!!!", "192.168.1.1"]
    expanded = loader.expand_targets(targets)
    assert "192.168.1.1" in expanded
    assert len(expanded) == 1
