# PLAN-034 First annual socioeconomic household model

Status: done
Lane: Individual and household histories
Milestone: Swedish 2024 accounts and first holdout
Implements: SPEC-034#REQ-001, SPEC-034#REQ-002, SPEC-034#REQ-003

Advance a scenario household through one year and compare independently held-out Swedish margins. The boundary is an opening state plus dated changes and explicit household and leave records. Currency is nominal 2024 SEK.

- [x] TASK-034-01 Implement monthly individual histories and household accounting. Own `nativity/household_economy.py`, `nativity/household_policy.py` and their unit tests. Use supplied adult states and child months to verify independent state changes, parental compensation, simultaneous arrivals and budget identities.
- [x] TASK-034-02 Freeze Swedish aggregates and run the first validation. Own the SCB reference fixture and its trace, the validation module, associated unit tests, and roadmap and model documentation. The held-out comparison can be constructed independently. Its illustrative household run uses the first task's accounting interface.

Acceptance evidence is a test run covering the accounting invariants and a report with frozen Swedish counts, holdout errors and two distinct assumed flows giving the same training margin.

Controller verification: focused tests failed before implementation. Then 55 unit tests, the non-unit suite, Ruff, mypy and Specks check passed. The frozen SCB comparison reported all eight BAS cells and four wage cells. The illustrative household reconciled wages, leave, child costs and benefits independently.

Changed files: ["nativity/household_economy.py","nativity/household_policy.py","nativity/socioeconomic_validation.py","tests/test_household_economy.py","tests/test_socioeconomic_validation.py","docs/scb-socioeconomic-2022-2024.csv","docs/scb-socioeconomic-2022-2024.csv.specks.json","docs/individmodell.md"]
