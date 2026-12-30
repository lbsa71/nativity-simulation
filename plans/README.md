# Plans

<!-- specks:index -->
- [PLAN-034 First annual socioeconomic household model](PLAN-034.md)
- [PLAN-035 Swedish housing-price reference](PLAN-035.md)
- [PLAN-036 Linked savings and small-house affordability](PLAN-036.md)
- [PLAN-037 Swedish housing-cost and budget audit](PLAN-037.md)
- [PLAN-038 Run the three research maps](PLAN-038.md)
- [PLAN-039 Test local norms and language against alternatives](PLAN-039.md)
- [PLAN-040 Family pathways and budgets](PLAN-040.md)
- [PLAN-041 Explore a simulated life](PLAN-041.md)
- [PLAN-042 SQLite for Livslopp](PLAN-042.md)
- [PLAN-043 Name histories](PLAN-043.md)
- [PLAN-044 Population diagnostics](PLAN-044.md)
- [PLAN-045 Reproductive clock](PLAN-045.md)
- [PLAN-046 Swedish opening population](PLAN-046.md)
- [PLAN-047 Next child decisions](PLAN-047.md)
- [PLAN-048 Bounded calibration](PLAN-048.md)
- [PLAN-049 External events and population pyramids](PLAN-049.md)
- [PLAN-050 Historical household calibration](PLAN-050.md)
- [PLAN-051 Long national backtests](PLAN-051.md)
- [PLAN-052 Female exposure benchmark](PLAN-052.md)
- [PLAN-053 Opening family generations](PLAN-053.md)
- [PLAN-054 Founder warmup and observation](PLAN-054.md)
- [PLAN-055 Convergence across initial conditions](PLAN-055.md)
- [PLAN-056 Replicate the preference contrast](PLAN-056.md)
- [PLAN-057 Swedish age structure check](PLAN-057.md)
- [PLAN-058 Swedish cohort catch-up](PLAN-058.md)
- [PLAN-059 Age mechanisms and attribution](PLAN-059.md)
- [PLAN-060 Swedish timing diagnostic](PLAN-060.md)
- [PLAN-061 Separate parity transitions and restart controls](PLAN-061.md)
- [PLAN-062 Measure time to the next child](PLAN-062.md)
- [PLAN-063 Swedish first births held fixed](PLAN-063.md)
- [PLAN-064 Swedish age, parity and recency at start](PLAN-064.md)
- [PLAN-065 Progression after the first child](PLAN-065.md)
- [PLAN-066 Joint readiness and waiting](PLAN-066.md)
- [PLAN-067 Fertility across partnerships](PLAN-067.md)
- [PLAN-068 Responses to waiting and inherited pair traits](PLAN-068.md)
- [PLAN-069 National and age-specific population trajectories](PLAN-069.md)
- [PLAN-070 Swedish birth turning points](PLAN-070.md)
- [PLAN-071 Statistical compatibility](PLAN-071.md)
- [PLAN-072 Recursive national controls](PLAN-072.md)
- [PLAN-073 First birth conditions](PLAN-073.md)
<!-- /specks:index -->

Design every plan and task to maximize safe subagent parallelism. Keep small plans simple. For large efforts, the supervisor groups independent lanes under an Epic. Use one scoped plan per milestone. Set Lane and Milestone together. State the outcome, file ownership, test inputs and acceptance evidence. Agree on interfaces first. List only real prerequisites in Requires as comma-separated SPEC-NNN#REQ-NNN IDs. Each must pass review before dispatch. Plans sharing a spec take turns. Explain any task ordering.

Catalogue every live plan, including blocked plans. Domain guides list their immediate children. Use independent PLAN-NNN.md files with Status: ready, an optional Epic label and a line such as Implements: SPEC-010#REQ-001, SPEC-020. Reserve each requirement once. Retire each plan after scoped review.
Run `npx @lbsa71/specks check` to validate the catalogues or `npx @lbsa71/specks index --fix` to repair entries and add missing guides.
