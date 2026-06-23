from nmap_unleashed.anonymizer.validators import is_ip, validate_target

def test_is_ip() -> None:
    assert is_ip("192.168.1.1") is True
    assert is_ip("scanme.nmap.org") is False

def test_validate_target() -> None:
    # This should pass without raising exceptions currently
    assert validate_target("1.1.1.1", True) is True
    assert validate_target("scanme.nmap.org", True) is False
