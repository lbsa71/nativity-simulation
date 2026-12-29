# Configurable synthetic life-course flow

The research maps in docs/aterkopplingar.md, docs/barnonskan.md and docs/forlossning.md are hypotheses. Exercise their whole topology without adopting a calibrated policy for the blocked research specifications.

### Functional Requirements

- **FR-001**: Expose all three diagrams as readable named signals and signed links, with simultaneous feedback, inspectable state, scenario overrides and a way to disable each link. Compare every identifier and directed link to the documentation and demonstrate a causal path from each graph to a decision or outcome.
- **FR-002**: Allow exact starting population, weighted birth cohorts, calendar start, duration, seed and ticks per year. Advance named people, households and places through education, employment, income, family costs, partner search, separation, moves, births, death and migration. Exercise both conception routes, continuing pregnancy, loss, termination, birth experience, twins and subsequent decisions. Conserve people, use annual hazard conversions and expose the experiment's competing-event convention.
- **FR-003**: Supply a reproducible CLI with a machine-readable scenario, graph and tick/cohort results, optional individual history, validation for unknown or invalid controls and explicitly synthetic interpretation. Demonstrate replay, ablation and multiple tick sizes without changing existing entry points.
