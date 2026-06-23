# CLI Regression Analysis

## Root Cause
The `scan` subcommand was configured with `context_settings=dict(ignore_unknown_options=True, allow_extra_args=True)` while simultaneously defining a positional argument `targets` with `nargs=-1`. Click's parser encountered a conflict between capturing arguments via the defined `targets` argument and allowing extra arguments through the context, leading to "Got unexpected extra argument" errors when valid arguments were provided.

## Affected Commands
- `nu scan`

## Reproduction Steps
```bash
./venv/bin/python3 -m nmap_unleashed.cli scan 127.0.0.1
```

## Proposed Fix
Remove `ignore_unknown_options=True` and `allow_extra_args=True` from the `scan` command decorator, as the `targets` argument with `nargs=-1` is sufficient to capture all positional arguments. 

## Risk Assessment
- Low. This change removes conflicting Click configurations.
- Backward compatibility is maintained as `targets` (`nargs=-1`) will still capture all positional arguments, which are then processed by the `TargetLoader`.
