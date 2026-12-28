# Historical demographic replay

Replay observed Swedish birth, death, immigration and emigration counts forward from an observed year-end stock. A closing age is the age attained in the observation year. The initial year is the year before the first step. Later stocks are comparison observations. An age-open group such as 95+ includes everyone of that age or older.

The first frozen SCB extract covers opening stock in 1967 and all four flows from 1968 to 1999. It includes a national comparison series. The source stock has a 95+ group in 1967 and a 100+ group from 1968 onward. Migration switches from TAB1211 to TAB1212 in 1997. This observed replay supplies a source audit. Choosing sources or holdout windows for predictive calibration remains a separate decision.

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels.

### Functional Requirements

- **FR-001**: The input MUST identify consecutive observations and complete sex and age groups for the selected window, reject missing or duplicate cells and required flow values, and harmonize every stock and flow to the coarsest open age in that window without splitting an observed open group.
- **FR-002**: The replay MUST age the opening stock, keep the oldest group open, apply the four gross flows at closing age, and report both an observed-opening one-year diagnostic and a continuous run that starts once. A negative implied continuous cell MUST stop propagation at that year, with sex, age and the implied count reported.
- **FR-003**: The command MUST report the years and open age used, annual observed-minus-implied population residuals and the mean of absolute residuals across age and sex cells, the four signed differences from the national gross flows, and the national-series residual separately. Missing adjustments and between-source differences MUST remain visible without modifying the observations.

## Acceptance examples

- An opening table with 95+ and a later table with 100+ are both aggregated to 95+. The previous 94-year-olds join the existing 95+ population. Age zero has no prior cohort and receives the recorded births and age-zero exits and entries. Years with only 100+ source tables retain that resolution.
- If an observed closing stock changes while the initial stock and flows stay the same, the current continuous result stays the same and its residual changes. Only the next one-year diagnostic takes the new observed stock as its opening input.
- If a step requires more exits than the available aged stock and entries, report the offending cells. The continuous results for that and following years are unavailable. The observed-opening diagnostics remain available, including for those years.
- For the frozen 1997 row, the classified series has 54 more immigrations and 531 more emigrations than the national series. The two annual residuals are +152 and −325 respectively. These distinctions stay in the output.
- From 1967 stock through 1999 at 95+, the continuous closing total is 8,858,469 against an observed 8,861,426. From 1996 stock through 1999 at 100+, it is 8,861,684. Run `python -m nativity.historical_replay --start-year 1968 --end-year 1999` to reproduce the first result.
