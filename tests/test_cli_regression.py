import subprocess

def test_cli_scan_regression():
    # Use subprocess to invoke the CLI directly
    result = subprocess.run(
        ["./venv/bin/python3", "src/nmap_unleashed/cli.py", "scan", "1.1.1.1"],
        env={"PYTHONPATH": "src"},
        capture_output=True,
        text=True
    )
    
    print(f"DEBUG: Output: {result.stdout}")
    print(f"DEBUG: Stderr: {result.stderr}")
    print(f"DEBUG: Exit Code: {result.returncode}")
    
    # Assert success.
    assert result.returncode == 0
