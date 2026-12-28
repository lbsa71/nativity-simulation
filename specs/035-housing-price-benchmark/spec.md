# Historical housing-price benchmark

The housing mechanism needs a transaction-based benchmark independent of any household-income or wealth model.

### Functional Requirements

- **FR-001**: The benchmark MUST compare a frozen level and a frozen annual growth reference for each of the Stockholm, Göteborg and Malmö metropolitan permanent-small-house markets. Use only 2015–2019 index data when setting both forecasts. Report signed index and relative errors for 2020–2025 and absolute error averages separately for the two references. Keep the published observations, forecast origin, geography, periods and index units visible.

### Acceptance examples

- With a doubling of the index from the first to last training year, the growth forecast carries that training growth forward. Changing a held-out observation only changes agreement with predictions.
- An omitted year, duplicate region-year or inconsistent period is rejected instead of silently shifting the comparison window.
- Use a separate real-source verification of the committed SCB extract. Unit tests use in-memory series.
