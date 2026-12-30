# PLAN-069 National and age-specific population trajectories

Status: active
Epic: Swedish historical calibration
Lane: Population history
Milestone: Reproduce the long age bridge and test sparse updates against frozen rates

Implements: SPEC-069#REQ-001, SPEC-069#REQ-002, SPEC-069#REQ-003, SPEC-069#REQ-004, SPEC-069#REQ-005, SPEC-069#REQ-006

Specks 0.11.1 version confirmed. Controller integrates the age panel after checking inputs. The older aggregate controls and scoring use separate modules. All lanes share year, model, observed and predicted counts. Verify synthetic fixtures before real data.

- [x] TASK-069-01 Age bridge, controls and projection.
- [x] TASK-069-02 Long benchmarks and coverage.
- [x] TASK-069-03 Dated pulses and adoption scenarios independent of age input recovery.
- [x] TASK-069-04 Compare shorter memory after recording the original benchmark.

Initial tests exposed missing historical modules, archive audit, event controls and short training support. Reproduced 1999 overlap and prior differences. All earlier outputs unchanged after the post hoc extension. [Evidence](../docs/sverige69.md). Independent retirement review remains open.
