# PLAN-041 Explore a simulated life

Status: active
Epic: Inspect family life
Lane: Offline viewer
Milestone: Select a person from a population and inspect dated events
Implements: SPEC-041#REQ-001, SPEC-041#REQ-002

Controller owns explore.py, viewer assets and test_explore.py. Consume event, person, tick and related IDs from World independently of individual route additions. Browser verification follows archive checks.

- [ ] TASK-041-01 Test read-only population archives.
- [ ] TASK-041-02 Verify filters, navigation and playback on a family run.
