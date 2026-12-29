"""Retrospective timing sensitivity on observed Swedish age schedules."""

import argparse
import csv
from math import floor
from pathlib import Path

from .age_panel import ROOT, YEARS, Row
from .swedish_counts import Record, ages, exposure
from .swedish_tables import fetch

# @spec SPEC-060#REQ-001 @adr ADR-034#DEC-001
type Curve = dict[int, float]
PERIODS = ((2016, 2024), (2012, 2024), (1983, 1990), (1990, 1999), (1999, 2010))


def download(path: Path) -> None:
    # @spec SPEC-060#REQ-001 @adr ADR-034#DEC-001
    data = fetch(
        "BE0101H/MedelAlder1",
        Region=["00"],
        Tid=list(map(str, YEARS)),
        BarnOrdning=["1", "Tot"],
        Foralder=["1", "2"],
    )
    lookup = {
        (int(y), order, parent): float(r["values"][0])
        for r in data
        for region, order, parent, y in [r["key"]]
        if region == "00"
    }
    if len(lookup) != 4 * len(YEARS) or len(lookup) != len(data):
        raise ValueError("Unexpected age table")
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["year", "first_mother", "first_father", "mother", "father"])
        for y in YEARS:
            writer.writerow([y, *[lookup[y, o, p] for o in ("1", "Tot") for p in ("2", "1")]])


def center(curve: Curve) -> float:
    # @spec SPEC-060#REQ-001 @adr ADR-034#DEC-001
    return sum(a * v for a, v in curve.items()) / sum(curve.values())


def shifted(curve: Curve, age: int, shift: float) -> float:
    # @spec SPEC-060#REQ-001 @adr ADR-034#DEC-001
    source = age - shift
    a = floor(source)
    fraction = source - a
    return curve.get(a, 0) * (1 - fraction) + curve.get(a + 1, 0) * fraction


def pace(previous: float, current: float) -> float:
    # @spec SPEC-060#REQ-002 @adr ADR-034#DEC-002
    if max(previous, current) >= 1:
        raise ValueError("Incompatible shift speed")
    return (1 - current) / (1 - previous)


def compare(data: dict[int, Record], start: int, end: int) -> list[Row]:
    # @spec SPEC-060#REQ-001 @adr ADR-034#DEC-001
    length = end - start

    def schedule(y: int) -> Curve:
        # @spec SPEC-060#REQ-001 @adr ADR-034#DEC-001
        return {a: data[y][f"b{a}"] / exposure(data[y - 1], data[y], a) for a in ages}

    old = schedule(start)
    previous = (center(old) - center(schedule(start - length))) / length
    delta = center(schedule(end)) - center(old)
    current = delta / length
    # @spec SPEC-060#REQ-002 @adr ADR-034#DEC-002
    modes = {
        "static": (0.0, 1.0),
        "past": (previous * length, 1.0),
        "shift": (delta, 1.0),
        "tempo": (delta, pace(previous, current)),
        "zero_prior": (delta, pace(0, current)),
    }
    predicted = {}
    for mode, (move, factor) in modes.items():
        predicted[mode] = {
            a: shifted(old, a, move) * factor * exposure(data[end - 1], data[end], a) for a in ages
        }
    rows = []
    for group, band in (
        ("all", ages),
        ("under30", range(15, 30)),
        ("age30_34", range(30, 35)),
        ("age35plus", range(35, 49)),
    ):
        first = sum(data[start][f"b{a}"] for a in band)
        last = sum(data[end][f"b{a}"] for a in band)
        row: Row = dict(
            start=start,
            end=end,
            group=group,
            shift_years=delta,
            previous=previous,
            current=current,
            initial=first,
            actual=last,
            tail_change=(data[end]["total"] - last) - (data[start]["total"] - first)
            if group == "all"
            else None,
        )
        row.update({name: sum(v[a] for a in band) for name, v in predicted.items()})
        if group == "all":
            denominator = data[start]["total"] - data[end]["total"]
            shortfall = row["static"] - last
            row["decline_share"] = (
                100 * (first - row["tempo"]) / denominator if denominator else None
            )
            row["rate_share"] = (
                100 * (row["static"] - row["tempo"]) / shortfall if shortfall else None
            )
        rows.append(row)
    return rows


def main() -> None:
    # @spec SPEC-060#REQ-002 @adr ADR-034#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--download-ages", type=Path)
    args = parser.parse_args()
    if args.download_ages:
        download(args.download_ages)
    with (ROOT / "docs/scb-cohorts57.csv").open(encoding="utf-8") as stream:
        data = {
            int(r["year"]): {k: int(v) for k, v in r.items() if v} for r in csv.DictReader(stream)
        }
    rows = [r for start, end in PERIODS for r in compare(data, start, end)]
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
