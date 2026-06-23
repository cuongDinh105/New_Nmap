# Phase 9.1 Coverage Report

| Name | Stmts | Miss | Cover | Missing Lines |
| :--- | :--- | :--- | :--- | :--- |
| `src/nmap_unleashed/anonymizer/__init__.py` | 3 | 0 | 100% | |
| `src/nmap_unleashed/anonymizer/exceptions.py` | 6 | 0 | 100% | |
| `src/nmap_unleashed/anonymizer/models.py` | 6 | 0 | 100% | |
| `src/nmap_unleashed/anonymizer/proxychains.py` | 11 | 0 | 100% | |
| `src/nmap_unleashed/anonymizer/tor_manager.py` | 19 | 6 | 68% | 11-23 |
| `src/nmap_unleashed/anonymizer/validators.py` | 8 | 0 | 100% | |
| **TOTAL** | **53** | **6** | **89%** | |

The missing lines in `tor_manager.py` correspond to the `NotImplementedError` in `get_external_ip` when `use_proxy=True`.
