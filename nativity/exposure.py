"""Conditional one-year birth estimates with frozen historical intensities."""

import csv
from pathlib import Path

from .backtest import Row, Series, source


def women(values: list[int]) -> int:
    # @spec SPEC-052#REQ-001 @adr ADR-026#DEC-001
    return sum(values[7:18:2])


def benchmark(data: Series, stocks: dict[int, int], train: int, first: int, last: int) -> list[Row]:
    # @spec SPEC-052#REQ-002 @adr ADR-026#DEC-002
    window = range(train, first)
    births = sum(data[y][1] for y in window)
    rate = births / sum(stocks[y - 1] for y in window)
    crude = births / sum(data[y - 1][0] for y in window)
    return [
        dict(
            train=train,
            first=first,
            year=y,
            women=stocks[y - 1],
            actual=data[y][1],
            female=stocks[y - 1] * rate,
            crude=data[y - 1][0] * crude,
            repeat=data[first - 1][1],
        )
        for y in range(first, last + 1)
    ]


def main() -> None:
    # @spec SPEC-052#REQ-001 @adr ADR-026#DEC-001
    data = source()
    with Path(__file__).with_name("pyramid.csv").open(encoding="utf-8") as stream:
        stocks = {int(y): women(list(map(int, values))) for y, _, *values in csv.reader(stream)}
    # @spec SPEC-052#REQ-002 @adr ADR-026#DEC-002
    windows = [(a, a + 10, a + 14) for a in range(1861, 2012, 15)]
    rows = []
    for train, first, last in [*windows, (2012, 2016, 2023)]:
        result = benchmark(data, stocks, train, first, last)
        rows.extend(result)
        for group in [result[:4], result[4:]] if first == 2016 else [result]:
            error = {
                k: 100
                * sum(abs(r[k] - r["actual"]) for r in group)
                / sum(r["actual"] for r in group)
                for k in ("female", "crude", "repeat")
            }
            print(
                group[0]["year"],
                group[-1]["year"],
                *(round(v, 2) for v in error.values()),
                error["female"] <= 5 and error["female"] < error["repeat"],
            )
    path = Path("outputs/exposure.csv")
    path.parent.mkdir(exist_ok=True)
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
