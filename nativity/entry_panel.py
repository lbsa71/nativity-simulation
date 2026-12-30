"""First births in Sweden with a fixed comparison against SPEC-072."""

import argparse
import csv
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from math import isclose
from pathlib import Path
from statistics import fmean
from zipfile import ZipFile

from .backtest import Row
from .chance_accuracy import precision
from .chance_panel import hfd, pack, shares
from .chance_path import State
from .chance_score import YEARS, Sample, assess, mean_path
from .cohort_path import Vector, frames, learn
from .controls_panel import Inputs, trial, verify
from .entry_context import parse
from .entry_effects import EXTRA, effects, factorial
from .entry_finance import FINANCE, adjusted
from .entry_rules import group, schedule, speed, trends
from .entry_sales import MARKET, modifiers
from .historical_bridge import DOCS, load
from .mortality_trend import fit, project
from .register_ledger import ledger
from .sibling_risk import AGES, Families, calibrate, history
from .turning_data import Cells
from .turning_panel import signals

# @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
type AgeRows = dict[tuple[int, int], tuple[float, float]]
type Totals = dict[str, Vector]


def summarize(counts: Cells, empty: dict[int, float]) -> dict[int, tuple[float, float]]:
    # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
    groups: dict[int, list[int]] = defaultdict(list)
    for a in AGES:
        groups[group(a)].append(a)
    return {
        k: (sum(counts[a, 1] for a in ages), fmean(empty[a] for a in ages))
        for k, ages in groups.items()
    }


def age_rows(y: int, counts: Cells, empty: dict[int, float]) -> AgeRows:
    # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
    result = {(y, k): v for k, v in summarize(counts, empty).items()}
    cohort = range(y - 1989, y - 1984)
    result[y, 1985] = (sum(counts[a, 1] for a in cohort), fmean(empty[a] for a in cohort))
    return result


def actual_ages(path: Path) -> AgeRows:
    # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
    births: dict[int, Cells] = defaultdict(dict)
    empty: dict[int, dict[int, float]] = defaultdict(dict)
    with ZipFile(path) as archive:
        for name in ("SWEbirthsVVbo.txt", "SWEexposRRpac.txt"):
            for line in archive.read(name).decode("utf-8-sig").splitlines()[3:]:
                v = line.split()
                if not v or int(v[0]) not in YEARS:
                    continue
                y, a = int(v[0]), int(v[1].strip("+-"))
                if name == "SWEbirthsVVbo.txt":
                    births[y][a, 1] = float(v[4])
                else:
                    empty[y][a] = float(v[2]) / sum(map(float, v[-5:]))
    return {k: v for y in YEARS for k, v in age_rows(y, births[y], empty[y]).items()}


def simulate(inputs: Inputs) -> tuple[list[Sample], AgeRows]:
    # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
    summary: AgeRows = {}

    def collect(y: int, counts: Cells, groups: Families) -> None:
        # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
        empty = {a: groups[a][0][0] / sum(map(sum, groups[a])) for a in AGES}
        for key, (n, p) in age_rows(y, counts, empty).items():
            total, share = summary.get(key, (0.0, 0.0))
            summary[key] = total + n, share + p

    samples = [trial(inputs, i, collect if 200 <= i < 1200 else None) for i in range(1400)]
    return samples, {k: (n / 1000, p / 1000) for k, (n, p) in summary.items()}


def prepare(job: tuple[str, Path]) -> tuple[Inputs, list[Row]]:
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
    scenario, path = job
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    name = scenario
    if scenario in MARKET:
        name = "PEHD" if scenario == "volume_no_rate" else "new_loans"
    data = frames(load(DOCS / "swedish69.csv"))
    counts, exposure = hfd(path)
    previous = {y: f for y, f in data.items() if y <= 2015}
    start = State(
        previous[2014].residents,
        previous[2015],
        counts[2015],
        learn(previous, 2016, 1)[1],
        signals(2016, {}, previous)["trend"],
    )
    migration = {y: (data[y].incoming, data[y].outgoing) for y in YEARS}
    base, slopes = fit(previous)
    death = {
        y: [project(q, f, y, "crisis") for q, f in zip(base, slopes, strict=True)] for y in YEARS
    }
    history_data = history(path)
    model = calibrate(previous, *history_data, "conditional")
    # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
    with (DOCS / "conditions73.csv").open(encoding="utf-8") as file:
        context = parse(csv.DictReader(file))
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    if name in FINANCE:
        with (DOCS / "mortgage73.csv").open(encoding="utf-8") as file:
            rates = {int(r["year"]): float(r[name]) for r in csv.DictReader(file)}
        context = adjusted(context, rates)
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    entry, factors = schedule(
        name, model.rates, context, speed(path), trends(previous, *history_data)
    )
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    if scenario in MARKET:
        with (DOCS / "sales73.csv").open(encoding="utf-8") as file:
            changes = modifiers(scenario, csv.DictReader(file))
        for row in factors:
            year, age = row["year"], row["attained"]
            multiplier = changes.get((year, age), 1.0)
            rate = entry[year][age] * multiplier
            if not 0 <= rate <= 1:
                raise ValueError("Invalid sales-adjusted risk")
            entry[year][age] = rate
            row.update(model=scenario, rate=rate, multiplier=multiplier)
    inputs = Inputs(start, shares(exposure[2015], 2015), migration, model, death, [], entry=entry)
    return inputs, factors


def compare(job: tuple[str, Path]) -> tuple[dict[str, list[Row]], Totals]:
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    scenario, path = job
    inputs, factors = prepare(job)
    start = inputs.initial
    data = frames(load(DOCS / "swedish69.csv"))
    counts, exposure = hfd(path)
    samples, age = simulate(inputs)
    # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
    runs = samples[200:1200]
    observed = pack([(data[y], counts[y], shares(exposure[y], y)) for y in YEARS])
    ranks, bands = assess(observed, samples[:200], runs, samples[1200:], sum(start.frame.born))
    accuracy, annual = precision(observed, runs)
    mean = mean_path(runs)
    _, balance = ledger(data, mean)
    actual = actual_ages(path)
    ages = []
    for i, y in enumerate(YEARS):
        for scores, ref in ((age, mean), (actual, observed)):
            if not isclose(
                sum(scores[y, k][0] for k in range(15, 46, 5)), ref.series["first"][i], abs_tol=0.1
            ):
                raise ValueError("Birth age mismatch")
    for (y, band), (n, p) in age.items():
        obs, share = actual[y, band]
        ages.append(
            dict(
                year=y,
                prior_band=band if band != 1985 else "cohort1985-89",
                first=n,
                observed=obs,
                error=n - obs,
                childless_pct=100 * p,
                hfd_exposure_pct=100 * share,
            )
        )
    output: dict[str, list[Row]] = {"factors": factors}
    for key, rows in (
        ("ranks", ranks),
        ("bands", bands),
        ("accuracy", accuracy),
        ("annual", annual),
        ("ledger", balance),
        ("ages", ages),
    ):
        if scenario == "base" and key != "ages":
            with (DOCS / f"{key}72.csv").open(encoding="utf-8") as file:
                verify(
                    [r for r in csv.DictReader(file) if r["model"] == "conditional"],
                    [dict(model="conditional", **r) for r in rows],
                )
        output[key] = [dict(model=scenario, **r) for r in rows]
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    totals = {k: [sum(s.series[k]) for s in runs] for k in ("first", "second", "born")}
    totals["siblings"] = [x - y for x, y in zip(totals["born"], totals["first"], strict=True)]
    return output, totals


def main() -> None:
    # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    parser.add_argument("--sales", action="store_true")
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=False)
    rows: dict[str, list[Row]] = defaultdict(list)
    totals: dict[str, Totals] = {}
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    names = list(MARKET) if args.sales else [*factorial(), *EXTRA, *FINANCE]
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        for name, (result, counts) in zip(
            names, executor.map(compare, product(names, [args.archive])), strict=True
        ):
            for key, values in result.items():
                rows[key].extend(values)
            totals[name] = counts
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    if args.sales:
        rows = {f"market_{key}": values for key, values in rows.items()}
    else:
        rows["effects"] = effects(totals)
    for key, table in rows.items():
        with (args.folder / f"{key}73.csv").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(table[0]))
            writer.writeheader()
            writer.writerows(table)


if __name__ == "__main__":
    main()
