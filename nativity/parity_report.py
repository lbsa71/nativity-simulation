"""Evaluate the frozen Swedish parity experiment, including opening controls."""

import argparse
import csv
from pathlib import Path
from statistics import mean

from .age_panel import ROOT, SEEDS, SIZE, Row
from .age_report import check, fit, interval
from .migration import OPENINGS
from .parity import ORDERS
from .parity_inputs import SOURCE
from .parity_panel import targets

# @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
ORIGINS = ("opening_siblings", "simulated_siblings", "multiple_siblings")
METRICS = (
    *ORDERS,
    "born",
    "siblings",
    *ORIGINS,
    *(f"women{i}" for i in range(4)),
    *(f"starts{i}" for i in range(4)),
)
type Series = dict[tuple[str, int, int, int], Row]


def ledger(row: Row) -> None:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    if (
        int(row["first"]) != int(row["b1"])
        or int(row["born"]) != sum(int(row[k]) for k in ORDERS)
        or int(row["siblings"]) != sum(int(row[k]) for k in ORDERS[1:])
        or int(row["siblings"]) != sum(int(row[k]) for k in ORIGINS)
    ):
        raise ValueError("Invalid parity or sibling origin")


def score(samples: list[list[float]], observed: list[float]) -> Row:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    estimate, spread = interval([mean(x) for x in samples])
    actual = mean(observed)
    annual = [mean(x) for x in zip(*samples, strict=True)]
    return dict(
        observed=actual,
        value=estimate,
        two_se=spread,
        bias=estimate - actual,
        mae=mean(abs(a - b) for a, b in zip(annual, observed, strict=True)),
        status=fit(estimate, spread, actual, 10),
    )


def read(path: Path) -> list[Row]:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def validate(panel: list[Row], restarts: list[Row]) -> Series:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    check(panel)
    data: Series = {}
    for row in panel + restarts:
        ledger(row)
        if row["case"] != "DPB":
            continue
        key = (row["variant"], int(row["start"]), int(row["seed"]), int(row["year"]))
        if key in data:
            raise ValueError("Duplicate restart")
        data[key] = row
    for start in OPENINGS:
        variants = ["fit", "original"] + (["empty"] if start == 2012 else [])
        for v in variants:
            for s in SEEDS:
                n = SIZE
                for y in range(start, 2025):
                    r = data[v, start, s, y]
                    if int(r["opening"]) != n:
                        raise ValueError("Restart discontinuity")
                    n += (
                        int(r["born"])
                        - int(r["deaths"])
                        + int(r["immigrants"])
                        - int(r["emigrants"])
                    )
                    if int(r["closing"]) != n:
                        raise ValueError("Restart imbalance")
    if len(data) != len(SEEDS) * sum((2025 - y) * (3 if y == 2012 else 2) for y in OPENINGS):
        raise ValueError("Unexpected restart")
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    for r in read(ROOT / "docs/age-panel59.csv"):
        if r["case"] == "DPB":
            ref = data["original", 2012, int(r["seed"]), int(r["year"])]
            if any(ref[k] != x for k, x in r.items()):
                raise ValueError("Original DPB changed")
    return data


def blocks(data: Series, source: list[Row]) -> list[Row]:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    actual = {int(r["year"]): r for r in source if r["age"] == "TOTAL"}
    baseline = targets(source)
    result = []
    for years in (range(2016, 2020), range(2020, 2025)):
        for i, k in enumerate(ORDERS):
            for v in ("constant", "original", "fit"):
                values = [
                    [
                        baseline[i]
                        if v == "constant"
                        else int(data[v, 2012, s, y][k]) * OPENINGS[2012] / SIZE
                        for y in years
                    ]
                    for s in SEEDS
                ]
                result.append(
                    dict(
                        period=f"{years[0]}-{years[-1]}",
                        order=k,
                        variant=v,
                        **score(values, [float(actual[y][k]) for y in years]),
                    )
                )
    return result


def trajectories(data: Series) -> list[Row]:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    result = []
    for v, start, y in sorted({(v, t, y) for v, t, _, y in data}):
        row: Row = dict(variant=v, start=start, year=y, elapsed=y - start)
        for k in METRICS:
            avg, se = interval(
                [float(data[v, start, s, y][k]) * OPENINGS[start] / SIZE for s in SEEDS]
            )
            row[k] = avg
            row[k + "_two_se"] = se
        result.append(row)
    return result


def main() -> None:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    data = validate(read(folder / "panel61.csv"), read(folder / "restarts61.csv"))
    for name, rows in [
        ("parity-check61", blocks(data, read(SOURCE))),
        ("paths61", trajectories(data)),
    ]:
        with (folder / (name + ".csv")).open("x", encoding="utf-8", newline="") as stream:
            out = csv.DictWriter(stream, fieldnames=list(rows[0]))
            out.writeheader()
            out.writerows(rows)


if __name__ == "__main__":
    main()
