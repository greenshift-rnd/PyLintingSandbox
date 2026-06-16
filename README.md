# PyLintingSandbox

Python utility stubs with intentional code quality issues for testing static analysis tooling.

**Not for production use.** All violations are deliberate.

## Violations present

| File | Rules |
|------|-------|
| `cloud_utils/importers.py` | F401, F811, F841 |
| `cloud_utils/formatters.py` | E711, E712, E501 |
| `cloud_utils/performance.py` | PERF101, PERF102, PERF203, PERF401 |
| `cloud_utils/analyzer.py` | C901, PLR0912, PLR0914 |
