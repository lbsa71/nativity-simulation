"""Standardize sibling trajectories to exact Swedish first births."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from collections.abc import Mapping
from math import sqrt
from pathlib import Path
from statistics import mean

from .age_panel import ROOT, SEEDS, SIZE, Row
from .first_lock import Targets, targets
from .first_panel import ARMS, COLUMNS
from .migration import OPENINGS
from .parity import ORDERS
from .parity_inputs import SOURCE
from .parity_report import ledger, read

# @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
type Counts = dict[str, float]
type Paths = dict[str, dict[int, Counts]]
type Data = dict[tuple[str, int, int], Row]
type Sample = dict[tuple[int, int, int], dict[str, int]]
MODES = ("free", "year", "exact", "live")
METRICS = (*ORDERS, "siblings", "entry", "new")


def allocation(target: dict[int, int], donors: dict[int, int]) -> dict[int, int]:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    out = {a: 0 for a, n in donors.items() if n > 0}
    if not out:
        raise ValueError("No first births in the donor year")
    for age, n in target.items():
        if n:
            use = age if age in out else min(out, key=lambda a: (abs(a - age), a))
            out[use] += n
    if sum(out.values()) != sum(target.values()):
        raise ValueError("Lost first births")
    return out


def cohort(target: dict[int, int], donors: Mapping[int, dict[str, int]]) -> tuple[Counts, Counts]:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    sizes = {a: r["n"] for a, r in donors.items()}
    allocated = allocation(target, sizes)
    annual = sum(target.values()) / sum(sizes.values())
    year: Counts = defaultdict(float)
    exact: Counts = defaultdict(float)
    for a, n in allocated.items():
        factor = n / sizes[a]
        for k, v in donors[a].items():
            if k != "n":
                year[k] += v * annual
                exact[k] += v * factor
    return year, exact


def spread(values: list[float]) -> float:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    avg = mean(values)
    return 2 * sqrt((len(values) - 1) / len(values) * sum((v - avg) ** 2 for v in values))


def change(series: dict[int, float], before: list[int], after: list[int]) -> float:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    return mean(series[y] for y in after) - mean(series[y] for y in before)


def check(rows: list[Row]) -> dict[str, Data]:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    data: dict[str, Data] = {a: {} for a in ARMS}
    for r in rows:
        ledger(r)
        key = (r["mode"], int(r["seed"]), int(r["year"]))
        group = data[r["arm"]]
        if key in group:
            raise ValueError("Duplicate run")
        group[key] = r
    for arm, (start, _, _) in ARMS.items():
        if len(data[arm]) != 2 * (2025 - start) * len(SEEDS):
            raise ValueError("Incomplete panel")
        for mode in ("free", "live"):
            for s in SEEDS:
                n = SIZE
                for y in range(start, 2025):
                    row = data[arm][mode, s, y]
                    if n != int(row["opening"]):
                        raise ValueError("Broken annual link")
                    n += (
                        int(row["born"])
                        - int(row["deaths"])
                        + int(row["immigrants"])
                        - int(row["emigrants"])
                    )
                    if n != int(row["closing"]):
                        raise ValueError("Population mismatch")
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    frozen = read(ROOT / "docs/spacing62.csv")
    frozen.extend(
        dict(r, arm="restart_reference")
        for r in read(ROOT / "docs/restarts61.csv")
        if r["start"] == "2020" and r["variant"] == "original"
    )
    if len(frozen) * 2 != len(rows):
        raise ValueError("Incomplete free control")
    for r in frozen:
        current = data[r["arm"]]["free", int(r["seed"]), int(r["year"])]
        if any(current[k] != v for k, v in r.items() if k != "variant"):
            raise ValueError("Free replay does not reproduce stored control")
    return data


def prepare(rows: list[Row], data: Data, years: range) -> Sample:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    sample: Sample = {}
    counts: Counter[tuple[int, str]] = Counter()
    for r in rows:
        if r["mode"] != "free":
            continue
        s, y, a = int(r["seed"]), int(r["year"]), int(r["age"])
        if (s, y, a) in sample or int(r["n"]) <= 0:
            raise ValueError("Invalid cohort")
        cells = {k: int(r[k]) for k in COLUMNS if r[k] != "0"}
        for k, v in cells.items():
            if int(k.split("_")[1]) < y or v < 0:
                raise ValueError("Invalid sibling history")
            counts[s, k] += v
        cells["n"] = int(r["n"])
        counts[s, f"b1_{y}"] += cells["n"]
        sample[s, y, a] = cells
    for s in SEEDS:
        for y in years:
            ref = data["free", s, y]
            for k in ORDERS:
                entry = 0 if k == "b1" else int(ref["entry_" + k])
                if counts[s, f"{k}_{y}"] + entry != int(ref[k]):
                    raise ValueError("Cohort history mismatch")
    return sample


def estimate(
    arm: str,
    data: Data,
    sample: Sample,
    source: Targets,
    omit: int | None,
    support: list[Row],
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    *,
    modes: tuple[str, ...] = MODES,
) -> Paths:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    start = ARMS[arm][0]
    years = range(start, 2025)
    seeds = [s for s in SEEDS if s != omit]
    scale = OPENINGS[start] / SIZE / len(seeds)
    donors: dict[int, dict[int, Counter[str]]] = {y: defaultdict(Counter) for y in years}
    for (s, y, a), r in sample.items():
        if s != omit:
            donors[y][a].update(r)
    projected: dict[str, Counts] = {"year": defaultdict(float), "exact": defaultdict(float)}
    for y, group in donors.items():
        annual, exact = cohort(source[y], group)
        for name, est in (("year", annual), ("exact", exact)):
            for k, value in est.items():
                projected[name][k] += value
        if omit is None:
            for a, n in source[y].items():
                used = min(group, key=lambda b: (abs(b - a), b))
                support.append(
                    dict(arm=arm, year=y, age=a, first=n, donor_age=used, donors=group[used]["n"])
                )
    paths: Paths = {mode: {} for mode in modes}
    for y in years:
        for mode in modes:
            src = "live" if mode == "live" else "free"
            raw = [data[src, s, y] for s in seeds]
            entry = {k: scale * sum(int(r["entry_" + k]) for r in raw) for k in ORDERS[1:]}
            if mode in projected:
                row = {k: entry[k] + projected[mode][f"{k}_{y}"] for k in ORDERS[1:]}
                row["b1"] = float(sum(source[y].values()))
            else:
                row = {k: scale * sum(int(r[k]) for r in raw) for k in ORDERS}
            row["siblings"] = sum(row[k] for k in ORDERS[1:])
            row["entry"] = sum(entry.values())
            row["new"] = row["siblings"] - row["entry"]
            paths[mode][y] = row
    return paths


def observations() -> dict[int, Counts]:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    result = {}
    for r in read(SOURCE):
        if r["age"] == "TOTAL":
            row = {k: float(r[k]) for k in ORDERS}
            row["siblings"] = sum(row[k] for k in ORDERS[1:])
            result[int(r["year"])] = row
    return result


def scores(arm: str, full: Paths, replicas: list[Paths]) -> list[Row]:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    actual = observations()
    windows = [("endpoints", [2016], [2024]), ("triennia", [2016, 2017, 2018], [2022, 2023, 2024])]
    if ARMS[arm][0] == 2020:
        windows = [("restart", [2021], [2024])]
    result = []
    for period, before, after in windows:
        for key in METRICS:
            effects: dict[str, list[float]] = {}
            for mode in MODES:
                effects[mode] = [
                    change({y: r[key] for y, r in run[mode].items()}, before, after)
                    for run in [full, *replicas]
                ]
            for mode, values in effects.items():
                contrast = [a - b for a, b in zip(values, effects["free"], strict=True)]
                row: Row = dict(
                    arm=arm,
                    period=period,
                    metric=key,
                    mode=mode,
                    change=values[0],
                    two_se=spread(values[1:]),
                    vs_free=contrast[0],
                    paired_two_se=spread(contrast[1:]),
                    observed=None,
                    gap=None,
                    mae=None,
                )
                if key in actual[2024]:
                    obs = change({y: r[key] for y, r in actual.items()}, before, after)
                    row.update(
                        observed=obs,
                        gap=values[0] - obs,
                        mae=mean(
                            abs(full[mode][y][key] - actual[y][key]) for y in range(2020, 2025)
                        ),
                    )
                result.append(row)
    return result


def main() -> None:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    groups = check(read(folder / "first63.csv"))
    histories = read(folder / "cohorts63.csv")
    source = targets()
    paths: list[Row] = []
    results: list[Row] = []
    support: list[Row] = []
    for arm, data in groups.items():
        sample = prepare([r for r in histories if r["arm"] == arm], data, range(ARMS[arm][0], 2025))
        full = estimate(arm, data, sample, source, None, support)
        replicas = [estimate(arm, data, sample, source, s, support) for s in SEEDS]
        results.extend(scores(arm, full, replicas))
        for mode, series in full.items():
            for y, row in series.items():
                paths.append(dict(arm=arm, mode=mode, year=y, **row))
    for name, rows in [("locked63", paths), ("residual63", results), ("support63", support)]:
        with (folder / (name + ".csv")).open("x", newline="", encoding="utf-8") as stream:
            out = csv.DictWriter(stream, fieldnames=list(rows[0]))
            out.writeheader()
            out.writerows(rows)


if __name__ == "__main__":
    main()
