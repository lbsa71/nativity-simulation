"""Account for national changes in live births by female cohort exposure and rate."""

import argparse
import csv
from collections.abc import Sequence
from math import isclose
from pathlib import Path

from .persistence import split
from .pyramid import TABLE
from .swedish_tables import ROOT, fetch

# @spec SPEC-057#REQ-001 @adr ADR-031#DEC-001
type Record = dict[str, int]
type Cells = Sequence[tuple[float, int]]
ages = range(15, 49)
years = range(1968, 2025)
tails = {"-14": "young", "49+": "old", "us": "unknown", "tot": "total"}
# @spec SPEC-057#REQ-002 @adr ADR-031#DEC-002
PERIODS = [(2012, 2024), (2016, 2024), (2021, 2024), (1983, 1990), (1990, 1999), (1999, 2010)]


def download(path: Path) -> None:
    # @spec SPEC-057#REQ-001 @adr ADR-031#DEC-001
    stocks = fetch(
        "BE0101A/BefolkningR1860N",
        Kon=["2"],
        Alder=list(map(str, range(14, 49))),
        Tid=list(map(str, range(1967, 2025))),
    )
    births = fetch(
        "BE0101H/FoddaK",
        Region=["00"],
        Kon=["1", "2"],
        AlderModer=[*map(str, ages), *tails],
        Tid=list(map(str, years)),
    )
    women = {
        (int(a), int(y)): int(r["values"][0])
        for r in stocks
        for a, sex, y in [r["key"]]
        if sex == "2"
    }
    born = {
        (a, sex, int(y)): int(r["values"][0])
        for r in births
        for region, a, sex, y in [r["key"]]
        if region == "00"
    }
    if len(women) != len(stocks) or len(born) != len(births):
        raise ValueError("Unexpected SCB cells")
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(
            ["year", *[f"w{i}" for i in range(14, 49)], *[f"b{i}" for i in ages], *tails.values()]
        )
        for y in range(1967, 2025):
            counts = [
                born[a, "1", y] + born[a, "2", y] if y in years else None
                for a in [*map(str, ages), *tails]
            ]
            writer.writerow([y, *[women[i, y] for i in range(14, 49)], *counts])


def exposure(previous: Record, current: Record, age: int) -> float:
    # @spec SPEC-057#REQ-001 @adr ADR-031#DEC-001
    return (previous[f"w{age - 1}"] + current[f"w{age}"]) / 2


def ledger(row: Record, annual: int) -> int:
    # @spec SPEC-057#REQ-001 @adr ADR-031#DEC-001
    if sum(row[f"b{a}"] for a in ages) + row["young"] + row["old"] + row["unknown"] != row["total"]:
        raise ValueError("Maternal ages do not sum to the SCB total")
    return annual - row["total"]


def compare(before: Cells, after: Cells) -> dict[str, float]:
    # @spec SPEC-057#REQ-002 @adr ADR-031#DEC-002
    x = sum(n for n, _ in before)
    y = sum(n for n, _ in after)
    size = mix = rate = fixed = 0.0
    for (n, b), (m, c) in zip(before, after, strict=True):
        _, rate_part = split(c, m, b, n)
        average_rate = (c / m + b / n) / 2
        size += (y - x) * (m / y + n / x) / 2 * average_rate
        mix += (m / y - n / x) * (x + y) / 2 * average_rate
        rate += rate_part
        fixed += (m - n) * b / n
    return dict(size=size, mix=mix, rate=rate, fixed_change=fixed)


def evaluate(path: Path) -> list[dict[str, float]]:
    # @spec SPEC-057#REQ-001 @adr ADR-031#DEC-001
    with path.open(encoding="utf-8", newline="") as stream:
        rows = [{k: int(v) for k, v in r.items() if v != ""} for r in csv.DictReader(stream)]
    if [r["year"] for r in rows] != list(range(1967, 2025)):
        raise ValueError("Missing or repeated Swedish year")
    by = {r["year"]: r for r in rows}
    with (ROOT / "annual.csv").open(encoding="utf-8") as stream:
        totals = {int(r["year"]): int(r["born"]) for r in csv.DictReader(stream)}
    with TABLE.open(encoding="utf-8") as stream:
        pyramid = {int(y): list(map(int, values)) for y, _, *values in csv.reader(stream)}
    for year, r in by.items():
        for start in range(15, 45, 5):
            if (
                sum(r[f"w{i}"] for i in range(start, start + 5))
                != pyramid[year][2 * (start // 5) + 1]
            ):
                raise ValueError("Female age band mismatch")
    gaps = {y: ledger(by[y], totals[y]) for y in years}
    cells = {y: [(exposure(by[y - 1], by[y], a), by[y][f"b{a}"]) for a in ages] for y in years}
    # @spec SPEC-057#REQ-002 @adr ADR-031#DEC-002
    result = []
    for a, b in PERIODS + [(y - 1, y) for y in years if y > 1968]:
        change = compare(cells[a], cells[b])
        tail = sum(by[b][k] - by[a][k] for k in ("young", "old", "unknown"))
        delta = by[b]["total"] - by[a]["total"]
        if not isclose(change["size"] + change["mix"] + change["rate"] + tail, delta, abs_tol=1e-7):
            raise ValueError("Incomplete accounting")
        result.append(
            dict(
                start=a,
                end=b,
                initial=by[a]["total"],
                final=by[b]["total"],
                delta=delta,
                **change,
                tail=tail,
                initial_gap=gaps[a],
                final_gap=gaps[b],
            )
        )
    return result


def main() -> None:
    # @spec SPEC-057#REQ-001 @adr ADR-031#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    if args.download:
        download(args.data)
    rows = evaluate(args.data)
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
