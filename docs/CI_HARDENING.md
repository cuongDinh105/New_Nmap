# CI Hardening Recommendations

1.  **Strict Warnings Mode:**
    *   Add `--strict-warnings` to `pytest.ini` to fail tests on any warning, ensuring cleaner code.
2.  **Failed Test on Resource Leak:**
    *   Integrate `pytest-leak-detector` or similar to explicitly test for live threads or unclosed resources after each test teardown.
3.  **Coverage Threshold:**
    *   Add `--cov-fail-under=90` to `pytest` execution to enforce a minimum coverage threshold for all new features.
4.  **Ruff/Mypy Enforcement:**
    *   Ensure CI pipeline runs `ruff check .` and `mypy src/` as mandatory stages.
5.  **Collect-only Stage:**
    *   Add `pytest --collect-only` as an early stage in the CI pipeline to quickly detect import errors (like the `textual` dependency issue encountered previously).
