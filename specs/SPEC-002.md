# SPEC-002 Phase 1 default scenario comparison

Status: implemented

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Phase 1 default scenario comparison

A default Phase 1 run MUST simulate scenarios A–D for all calendar years from 1920 through 2050 from a synthetic starting population of 100,000 per scenario and write comparable CSV results.

### Acceptance criteria

- Run `python -m nativity` without scenario or end-year options in an empty working directory that can import the project. The default destination is `outputs`.
- `annual.csv` and `completed_cohorts.csv` each contain 524 distinct scenario-year rows. Every scenario has the same 131 calendar years, and each 1920 starting population is 100,000 within floating-point tolerance.
- `fertility_by_age.csv` has 35 age rows per scenario-year, covering ages 15–49. `population_by_age.csv` has 101 age rows per scenario-year, covering ages 0–99 and the 100+ group. Each table uses the same columns across scenarios.

### Evidence

[README quick start](../README.md#kör-fas-1), [scenario and population constants](../nativity/inputs.py), and the [CSV writer](../nativity/__main__.py).

[ADR-002#DEC-001](../adrs/ADR-002.md#dec-001-configure-the-run-at-the-command-line)
