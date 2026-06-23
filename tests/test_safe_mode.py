from nmap_unleashed.anonymizer.validators import validate_safe_mode

def test_safe_mode_blocks_A():
    assert validate_safe_mode(["-A", "-T4"]) is False

def test_safe_mode_blocks_O():
    assert validate_safe_mode(["-O", "-p80"]) is False

def test_safe_mode_blocks_sU():
    assert validate_safe_mode(["-sU", "-T4"]) is False

def test_safe_mode_allows_safe_flags():
    assert validate_safe_mode(["-sS", "-T4"]) is True
