# Specifications

<!-- specks:index -->
- [SPEC-001 Total live births by age](001-live-births/specks.md)
- [SPEC-002 Phase 1 default scenario comparison](SPEC-002.md)
- [SPEC-003 Phase 1 run filtering](SPEC-003.md)
- [SPEC-004 Expected annual state flows](SPEC-004.md)
- [SPEC-005 Standard-library runtime](SPEC-005.md)
- [SPEC-006 Separated life-course mechanisms](SPEC-006.md)
- [SPEC-007 Conditional state transitions](SPEC-007.md)
- [SPEC-008 Reproductive event chain](SPEC-008.md)
- [SPEC-009 Latent parental motivation](SPEC-009.md)
- [SPEC-010 Parenthood and childfree values](SPEC-010.md)
- [SPEC-011 Default-path reproduction](SPEC-011.md)
- [SPEC-012 Partner matching market](SPEC-012.md)
- [SPEC-013 Event-history timing](SPEC-013.md)
- [SPEC-014 Swedish intention calibration](SPEC-014.md)
- [SPEC-015 Heterogeneous economic uncertainty](SPEC-015.md)
- [SPEC-016 Period and cohort fertility benchmark](SPEC-016.md)
- [SPEC-017 SCB observation layer](SPEC-017.md)
- [SPEC-018 Separate population projection](SPEC-018.md)
- [SPEC-019 Separate normative evaluation](SPEC-019.md)
- [SPEC-020 Simulation outcome ledger](SPEC-020.md)
- [SPEC-021 Monte Carlo ensembles](SPEC-021.md)
- [SPEC-022 Bayesian likelihood-free calibration](SPEC-022.md)
- [SPEC-023 Competing explanatory models](SPEC-023.md)
- [SPEC-024 Measurement map](SPEC-024.md)
- [SPEC-025 Observable-node data catalogue](SPEC-025.md)
- [SPEC-026 Empirical transition hazards](SPEC-026.md)
- [SPEC-027 Priors and identification analysis](SPEC-027.md)
- [SPEC-028 Historical counterfactual experiments](SPEC-028.md)
- [SPEC-029 Constant-motivation falsification milestone](SPEC-029.md)
- [SPEC-030 Synthetic dating-app selection null test](030-dating-app-null/specks.md)
- [SPEC-031 Historical demographic replay](031-historical-replay/specks.md)
- [SPEC-032 Individual socioeconomic and personal life-course state](SPEC-032.md)
- [SPEC-033 Archive extension to 1966](SPEC-033.md)
- [SPEC-034 Annual socioeconomic histories and household accounts](034-socioeconomic-households/specks.md)
- [SPEC-035 Historical housing-price benchmark](035-housing-price-benchmark/specks.md)
- [SPEC-036 Household saving and housing-market experiments](036-savings-housing/specks.md)
- [SPEC-037 Audit housing costs and disposable budget room](037-housing-cost-audit/specks.md)
- [SPEC-038 Configurable synthetic life-course flow](038-synthetic-flow/specks.md)
- [SPEC-039 Language and justification in the synthetic flow](SPEC-039.md)
- [SPEC-040 Experimental family paths](SPEC-040.md)
- [SPEC-041 Inspect a synthetic population offline](SPEC-041.md)
- [SPEC-042 Follow multi-generation runs in SQLite](SPEC-042.md)
- [SPEC-043 Dated synthetic names](SPEC-043.md)
- [SPEC-044 Explain population growth and time steps](SPEC-044.md)
- [SPEC-045 Reproductive clock](SPEC-045.md)
- [SPEC-046 Swedish opening population](SPEC-046.md)
- [SPEC-047 Next child decisions](SPEC-047.md)
- [SPEC-048 Bounded Swedish calibration](SPEC-048.md)
- [SPEC-049 External events and population pyramids](SPEC-049.md)
- [SPEC-050 Historical household calibration](SPEC-050.md)
- [SPEC-051 Long national backtests](SPEC-051.md)
- [SPEC-052 Female exposure benchmark](SPEC-052.md)
- [SPEC-053 Opening family generations](SPEC-053.md)
- [SPEC-054 Founder warmup and observation](SPEC-054.md)
- [SPEC-055 Convergence across initial conditions](SPEC-055.md)
- [SPEC-056 Persistence of a temporary preference difference](SPEC-056.md)
- [SPEC-057 Swedish birth counts and age structure](SPEC-057.md)
- [SPEC-058 Swedish cohort catch-up](SPEC-058.md)
- [SPEC-059 Age, timing and partner counterfactuals](SPEC-059.md)
- [SPEC-060 Swedish timing diagnostic](SPEC-060.md)
- [SPEC-061 Swedish parity calibration and restart experiment](SPEC-061.md)
- [SPEC-062 Time since the previous birth](SPEC-062.md)
- [SPEC-063 Swedish first births as external input](SPEC-063.md)
- [SPEC-064 Swedish histories before the opening date](SPEC-064.md)
- [SPEC-065 From previous child to next delivery](SPEC-065.md)
- [SPEC-066 Waiting with open plans](SPEC-066.md)
- [SPEC-067 Persistent conception differences and partner changes](SPEC-067.md)
- [SPEC-068 Unsuccessful attempts, continuation and union stability](SPEC-068.md)
- [SPEC-069 Historic population paths and 95 percent diagnostics](SPEC-069.md)
- [SPEC-070 Swedish birth turning points](SPEC-070.md)
- [SPEC-071 Statistical compatibility of Swedish population paths](SPEC-071.md)
- [SPEC-072 Swedish sibling, mortality and registration controls](SPEC-072.md)
- [SPEC-073 First births and joint conditions](SPEC-073.md)
- [SPEC-074 Swedish discrepancy audit](SPEC-074.md)
- [SPEC-075 Swedish sibling transitions under cost pressure](SPEC-075.md)
- [SPEC-076 Swedish pandemic sibling timing](SPEC-076.md)
- [SPEC-077 A third child after 2021](SPEC-077.md)
<!-- /specks:index -->

Describe one durable capability in SPEC-NNN.md or in a numbered folder with specks.md. List a paired Spec Kit folder through its specks.md. Link to an unpaired spec.md for authoring. Use a Status line with ready, active, blocked, implemented (existing behavior, no dispatch or approval) or done in Specks records. Link each requirement to a decision. Domain guides list their immediate children.

Run `npx @lbsa71/specks check` to validate the catalogues or `npx @lbsa71/specks index --fix` to repair entries and add missing guides.

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

Previous question: Error: The command runtime could not be provisioned on two attempts, so I cannot read the required specification skill, README.md, or specs/README.md. Please restore the repository command runtime and retry this worker.

Decision: Retry in the independently launched Windows user shell. A Codex 0.180.0 read-only worker in this launch context successfully read the diagnostic fixture; the nested desktop worker reproduced the provisioning error before Specks was involved.

Previous question: Error: Required specification skill is unreadable: `C:\Users\lbsa7\AppData\Local\npm-cache\_npx\2d20708d32c1a765\node_modules\@lbsa71\specks\dist\plugins\specification\specks\skills\specification\SKILL.md`. Two read-only attempts returned `Access is denied`; please grant read access and retry.

Decision: Retry from the independently launched Windows shell using a temporary npm cache. The specification skill there is byte-identical to the pinned 0.11.0 package; the worker reported access denied for the previous default npm cache path.

Intent: b49481449aa257ec3a494d962e04ddf0f4dcd7ca34ba11dbdd8909053f78ec78
