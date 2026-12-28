# SPEC-032 Individual socioeconomic and personal life-course state

Status: blocked

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

## REQ-001 Individual socioeconomic and personal life-course state

The individual research model MUST represent education, employment and income, housing, contraceptive status, biological fertility, identity, and social-network state as distinct time-indexed variables alongside demographic and reproductive state. Each changing variable MUST have an explicit transition, while fixed variables MUST be declared immutable. This covers the agent state and update cycle proposed in README §§2 and 15 but not required by SPEC-006 through SPEC-015.

The research target is a yearly history for each person linked to their household and location. The planned yearly record MUST cover highest completed education and current enrolment, employment and work intensity, own earnings and transfers, household disposable income, housing tenure and cost, opportunities to meet partners and formed partnerships, and moves within Sweden, immigration and emigration. A yearly record MUST allow distinct events within a year where event order or exposure changes the outcome. The detailed within-year rules remain part of the reproductive and partnership specifications.

### Draft acceptance criteria

- In an approved individual history fixture, initialize each approved state variable. Record its update or explicitly retain its value at each applicable event.
- Demonstrate a change in one approved socioeconomic variable can be observed independently of partnership, reproductive and demographic states.
- Identify which state variables have data-supported transitions and which still require an observation or approved assumption.
- Run a history in which a domestic move changes location and can change housing cost without changing the resident population of Sweden. Account for departures from and entries into that population separately.
- Separately validate the distribution of annual states and the probability of transitions between them. An observed annual income distribution, for example, supplies a comparison for levels and says nothing on its own about how wages change for the same people after a birth.
- Document which Swedish observation constrains each proposed transition, the population and reference period it covers, and which observation is held out. Record overseas evidence with its source population and the assumptions needed to apply it to Sweden.
- For housing and household finances, compare matched histories and observed groups by numbers of children, including 0 through 5 and 6 or more. Check income after taxes and transfers, cumulative liquid saving, debt, and housing equity against separate outcomes wherever observations permit. Preserve the population, age or exposure, and period of each measure.
- Evaluate shared market prices and household-specific housing commitments separately. Where institutional amounts set prices or fees, verify with dated tariff or price lists. Use independent observed transactions to check a model of market prices. Use [the frozen price benchmark](035-housing-price-benchmark/specks.md) for the initial small-house comparison.

[ADR-003#DEC-005](../adrs/ADR-003.md#dec-005-proposed-composition-of-individual-state)

The first slice is [annual socioeconomic histories and household accounts](034-socioeconomic-households/specks.md). The broader requirement remains open for later slices.

Question: Approve the evidence for joint Swedish transitions, detailed ordering of competing events and holdouts for the broader life-course model. The sequencing of reproductive, identity and social-network components remains open.
