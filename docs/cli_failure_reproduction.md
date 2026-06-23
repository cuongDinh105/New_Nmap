============================= test session starts ==============================
platform linux -- Python 3.13.12, pytest-9.0.3, pluggy-1.6.0 -- /home/kali/NewScan-Nmap/venv/bin/python3
cachedir: .pytest_cache
rootdir: /home/kali/NewScan-Nmap
configfile: pyproject.toml
plugins: asyncio-1.4.0, cov-7.1.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 6 items

tests/test_phase_1.py::test_config_defaults PASSED
tests/test_phase_1.py::test_logger_setup INFO     test message                                                                                                                                             test_phase_1.py:19
PASSED
tests/test_phase_1.py::test_cli_help PASSED
tests/test_phase_1.py::test_cli_no_targets FAILED
tests/test_phase_1.py::test_load_config_file PASSED
tests/test_phase_1.py::test_logger_duplicate_setup PASSED

=================================== FAILURES ===================================
_____________________________ test_cli_no_targets ______________________________

    def test_cli_no_targets() -> None:
        runner = CliRunner()
        result = runner.invoke(cli, ["scan"], prog_name="nu")
>       assert "Error: No valid targets specified." in result.output
E       AssertionError: assert 'Error: No valid targets specified.' in 'DEBUG: Initializing and starting listener\nINFO     Nmap Unleashed starting...                                                                                                                                        cli.py:54\nfast: -F -sV (BUILTIN)\nintense: -p- -A (BUILTIN)\nstealth: -sS -T2 (BUILTIN)\nservice: -sV (BUILTIN)\nweb: -sV -sC --script=http-title (BUILTIN)\nsafe: -sS -sV -T2 (BUILTIN)\nDEBUG: Stopping listener\n'
E        +  where 'DEBUG: Initializing and starting listener\nINFO     Nmap Unleashed starting...                                                                                                                                        cli.py:54\nfast: -F -sV (BUILTIN)\nintense: -p- -A (BUILTIN)\nstealth: -sS -T2 (BUILTIN)\nservice: -sV (BUILTIN)\nweb: -sV -sC --script=http-title (BUILTIN)\nsafe: -sS -sV -T2 (BUILTIN)\nDEBUG: Stopping listener\n' = <Result okay>.output

tests/test_phase_1.py:36: AssertionError
------------------------------ Captured log call -------------------------------
INFO     nmap_unleashed:cli.py:54 Nmap Unleashed starting...
=========================== short test summary info ============================
FAILED tests/test_phase_1.py::test_cli_no_targets - AssertionError: assert 'Error: No valid targets specified.' in 'DEBUG: Initializing and starting listener\nINFO     Nmap Unleashed starting...                                                                                                                                        cli.py:54\nfast: -F -sV (BUILTIN)\nintense: -p- -A (BUILTIN)\nstealth: -sS -T2 (BUILTIN)\nservice: -sV (BUILTIN)\nweb: -sV -sC --script=http-title (BUILTIN)\nsafe: -sS -sV -T2 (BUILTIN)\nDEBUG: Stopping listener\n'
 +  where 'DEBUG: Initializing and starting listener\nINFO     Nmap Unleashed starting...                                                                                                                                        cli.py:54\nfast: -F -sV (BUILTIN)\nintense: -p- -A (BUILTIN)\nstealth: -sS -T2 (BUILTIN)\nservice: -sV (BUILTIN)\nweb: -sV -sC --script=http-title (BUILTIN)\nsafe: -sS -sV -T2 (BUILTIN)\nDEBUG: Stopping listener\n' = <Result okay>.output
========================= 1 failed, 5 passed in 2.13s ==========================
