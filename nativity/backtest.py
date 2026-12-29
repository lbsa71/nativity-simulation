"""Retrospective national tests with disjoint training and control blocks."""

import csv
from collections.abc import Mapping
from pathlib import Path
from statistics import mean
from typing import Any

# @spec SPEC-051#REQ-001 @adr ADR-025#DEC-001
type Series = Mapping[int, tuple[int, int, int, int | None, int | None]]
type Row = dict[str, Any]
KEYS = ("population", "born", "deaths", "immigrants", "emigrants")
WINDOWS = (
    (1770, 1774),
    (1806, 1810),
    (1866, 1870),
    (1885, 1889),
    (1916, 1920),
    (1941, 1945),
    (1966, 1970),
    (1986, 1990),
    (2001, 2005),
    (2016, 2025),
)


def source() -> Series:
    # @spec SPEC-051#REQ-001 @adr ADR-025#DEC-001
    with Path(__file__).with_name("annual.csv").open(encoding="utf-8") as stream:
        return {
            int(y): (int(n), int(b), int(d), int(i) if i else None, int(e) if e else None)
            for y, n, b, d, i, e in list(csv.reader(stream))[1:]
        }


def project(data: Series, first: int, last: int, mode: str) -> list[Row]:
    # @spec SPEC-051#REQ-002 @adr ADR-025#DEC-002
    training = range(first - 10, first)
    full = all(data[y][3] is not None and data[y][4] is not None for y in training)
    if mode not in ("free", "given", "given_deaths", "repeat") or (
        not full and mode.startswith("given")
    ):
        raise ValueError("gross controls missing or invalid scenario")
    exposure = sum(data[y - 1][0] for y in training)
    rates = [sum(data[y][j] or 0 for y in training) / exposure for j in range(1, 5 if full else 3)]
    stock = float(data[first - 1][0])
    rows = []
    for y in range(first, last + 1):
        flows = [v * stock for v in rates]
        if mode == "repeat":
            flows = [float(v) for v in data[first - 1][1 : len(rates) + 1] if v is not None]
        if mode.startswith("given"):
            _, _, deaths, entries, exits = data[y]
            if entries is None or exits is None:
                raise ValueError("missing gross control")
            flows[2:] = [float(entries), float(exits)]
            if mode == "given_deaths":
                flows[1] = float(deaths)
        if full:
            stock += flows[0] - flows[1] + flows[2] - flows[3]
        rows.append(
            dict(
                first=first,
                year=y,
                mode=mode,
                population=stock if full else None,
                born=flows[0],
                deaths=flows[1],
                immigrants=flows[2] if full else None,
                emigrants=flows[3] if full else None,
            )
        )
    return rows


def main() -> None:
    # @spec SPEC-051#REQ-002 @adr ADR-025#DEC-002
    data = source()
    path = Path("outputs/backtest.csv")
    path.parent.mkdir(exist_ok=True)
    records = []
    for first, last in WINDOWS:
        for mode in ("repeat", "free", "given", "given_deaths"):
            if first < 1885 and mode.startswith("given"):
                continue
            rows = project(data, first, last, mode)
            for row in rows:
                y = row["year"]
                n, b, d, i, e = data[y]
                row.update({"actual_" + k: v for k, v in zip(KEYS, data[y], strict=True)})
                row["residual"] = (
                    None if i is None or e is None else n - data[y - 1][0] - b + d - i + e
                )
            records.extend(rows)
            scores = {}
            for k in KEYS[1:]:
                if (
                    rows[0][k] is None
                    or (mode.startswith("given") and k in KEYS[3:])
                    or (mode == "given_deaths" and k == "deaths")
                ):
                    continue
                actual = [r["actual_" + k] for r in rows]
                scores[k] = round(
                    100 * mean(abs(r[k] - r["actual_" + k]) for r in rows) / mean(actual), 2
                )
            if rows[-1]["population"] is not None:
                scores["terminal"] = round(abs(rows[-1]["population"] - data[last][0]))
            print(first, mode, scores)
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


if __name__ == "__main__":
    main()
