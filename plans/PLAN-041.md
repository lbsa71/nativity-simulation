# PLAN-041 Explore a simulated life

Status: active
Epic: Inspect family life
Lane: Offline viewer
Milestone: Select a person from a population and inspect dated events
Implements: SPEC-041#REQ-001, SPEC-041#REQ-002

Controller owns explore.py, viewer assets and test_explore.py. Consume event, person, tick and related IDs from World independently of individual route additions. Browser verification follows archive checks.

- [x] TASK-041-01 Test read-only population archives.
- [x] TASK-041-02 Verify filters, navigation and playback on a family run.

Observed missing explore module before implementation. Seeded outputs match with and without observation. Verified both local files in Chromium, including navigation between relatives, playback, event jumps, filters, empty results, exits, scenario and 390px mobile layout. 119 unit tests, 6 integration tests, Ruff and mypy passed. [Reproduction](../docs/familjeliv.md). Independent retirement review remains open.
