"""Fixed illustrative pulses and gradual adoption, independent of observed outcomes."""

from .backtest import Row, Series


def pulse(year: int) -> float:
    # @spec SPEC-069#REQ-005 @adr ADR-043#DEC-005
    return 1.1 if year == 2020 else 1.0


def cases(data: Series) -> list[Row]:
    # @spec SPEC-069#REQ-005 @adr ADR-043#DEC-005
    result: list[Row] = []
    for date, metric, index, length in (
        (1801, "deaths", 2, 5),
        (1816, "deaths", 2, 5),
        (1918, "deaths", 2, 1),
        (1965, "born", 1, 5),
        (2020, "deaths", 2, 1),
    ):
        for start in (date, date - 10):
            training = range(start - 5, start)
            rate = sum(data[y][1] if index == 1 else data[y][2] for y in training) / sum(
                data[y - 1][0] for y in training
            )
            for j in range(length):
                y = start + j
                shift = 0.1 if length == 1 else -0.01 * (j + 1)
                base = rate * data[y - 1][0]
                observed = data[y][index]
                assert observed is not None
                result.append(
                    dict(
                        date=date,
                        start=start,
                        year=y,
                        metric=metric,
                        shift=shift,
                        actual=observed,
                        base=base,
                        changed=base * (1 + shift),
                        base_error=abs(base - observed),
                        error=abs(base * (1 + shift) - observed),
                        reverse_error=abs(base * (1 - shift) - observed),
                    )
                )
    return result
