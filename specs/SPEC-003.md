# SPEC-003 Phase 1 run filtering

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Phase 1 run filtering

The Phase 1 CLI MUST accept repeated scenario selections, an inclusive end year and an output directory. Execution MUST start in 1920 and include only the selected scenarios through the requested year.

### Acceptance criteria

- `--scenario A --scenario D --end-year 2025` writes 106 annual rows per selected scenario, ending in 2025, and excludes B and C from all four tables.
- Repeated occurrences of the same scenario produce one run for that scenario, in the order of its first appearance. A valid `--output-dir` containing spaces receives all four CSVs.
- An unknown scenario or an end year outside 1920–2050 exits with an argument error before creating the requested output directory.

### Evidence

[README quick start](../README.md#kör-fas-1), [CLI parsing](../nativity/__main__.py), and the [CLI smoke test](../tests/integration/test_cli.py).

[ADR-002#DEC-001](../adrs/ADR-002.md#dec-001-configure-the-run-at-the-command-line)
