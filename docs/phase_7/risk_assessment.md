# Phase 7: Risk Assessment

| Risk | Impact | Mitigation Strategy |
| :--- | :--- | :--- |
| **Large Dataset Memory Exhaustion** | High | Use `lxml.iterparse` for streaming; avoid loading all XMLs into DOM at once. |
| **Corrupt XML Input** | Medium | Implement granular `try-except` blocks around each file; skip and log individual corrupt files. |
| **Duplicate Data Inconsistency** | Medium | Define merge strategy: latest data overwrites, or accumulate (e.g., ports). Default to accumulation of open ports. |
| **HTML Generation Performance** | Low | Use pre-compiled `Jinja2` templates. |
| **Permission/IO Failures** | Medium | Atomic write operations (temp file + rename). |
