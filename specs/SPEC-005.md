# SPEC-005 Standard-library runtime

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Standard-library runtime

Phase 1 MUST run on the documented Python 3.12 environment using only the Python standard library.

### Acceptance criteria

- From the checkout, `python -S -m nativity --scenario A --end-year 1920 --output-dir <empty-directory>` exits successfully and writes all four CSVs. The `-S` option excludes normal site-package loading.
- A checkout runs without installing `requirements-dev.txt`. Ruff and mypy are development tools.

### Evidence

[README quick start](../README.md#kör-fas-1), [CLI imports](../nativity/__main__.py), and [development dependencies](../requirements-dev.txt).

[ADR-002#DEC-002](../adrs/ADR-002.md#dec-002-keep-runtime-dependencies-in-the-standard-library)
