# PLAN-074 Audit Swedish outcomes

Status: active
Epic: Swedish historical calibration
Lane: Diagnostics
Milestone: Locate and reconcile observed and simulated gaps

Implements: SPEC-074#REQ-001, SPEC-074#REQ-002, SPEC-074#REQ-003, SPEC-074#REQ-004, SPEC-074#REQ-005, SPEC-074#REQ-006

npx @lbsa71/specks@0.11.1 --version returned 0.11.1. SPEC-074 and ADR-048 were recorded first. Four independent readers return lists of rows, tested in tests/test_audit74.py. The writer consumes only checked tables. No change to forecasts or acceptance limits.

- [x] TASK-074-01 Own audit_inventory.py. Check a representative disabled option, all nodes, links and defaults once against in-memory fixtures.
- [x] TASK-074-02 Own audit_overview.py. Test cancellation, first miss, stock handling and malformed years. Check all 30 scenarios.
- [x] TASK-074-03 Own audit_population.py and observer hooks in entry_panel.py and controls_panel.py. Test parity conservation, rate effects and empty denominators. Repeat PEHD and verify annual identities.
- [x] TASK-074-04 Own audit_economy.py. Test signed differences, unavailable comparisons and units. Recompute Swedish household studies.
- [x] TASK-074-05 Own audit_panel.py, evidence tables and Swedish report. Integrate after four independent readers. Verify outputs and existing gates.
- [x] TASK-074-06 Own audit_individual.py and extend inventory and export after reader integration. Test fixed scaling, seed coverage and input exclusion. Check archived 2016–23 results by mode. Verify optional fallback multipliers at use sites.
- [x] TASK-074-07 Own audit_view.py. After the exports, check deterministic rendering with a synthetic panel including missing and zero, exercise filtering and verify the standalone page.

Failing fixtures preceded implementation. All 278 unit tests and 16 integration tests pass. Ruff and mypy pass. The 30 scenario rerun matched all 15 SPEC-073 files byte for byte. Verified all decompositions, population balances, coverage and seven Chrome tabs including sort, search and scenario changes. [Results and limitations](../docs/avvikelser.md). Independent retirement review remains open.
