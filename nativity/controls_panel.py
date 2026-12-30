"""Frozen 2016–2024 comparisons of sibling risk, survival and registration."""

import argparse
import csv
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from pathlib import Path
from random import Random
from statistics import fmean

from .backtest import Row
from .chance_accuracy import precision
from .chance_panel import Migration, Record, flows, hfd, pack, shares, simulate, update
from .chance_path import Pair, State, blocks, step, training
from .chance_score import YEARS, Sample, assess, mean_path
from .cohort_path import Frame, Vector, frames, learn
from .historical_bridge import DOCS, load
from .mortality_trend import fit, project
from .register_ledger import ledger, reconcile
from .sibling_risk import (
    AGES,
    Families,
    Schedule,
    Third,
    calibrate,
    family_year,
    history,
    integer_counts,
)
from .turning_data import Cells
from .turning_panel import signals
from .turning_signals import signal

# @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
BASE = "benefit_now_counts"
ARMS = {
    BASE: ("original", "recursive"),
    "mortality_only": ("original", "crisis"),
    "age": ("age", "crisis"),
    "parity": ("parity", "crisis"),
    "spacing_only": ("spacing", "recursive"),
    "level": ("spacing", "level"),
    "trend": ("spacing", "trend"),
    "placebo": ("spacing", "placebo"),
    "joint": ("spacing", "crisis"),
    "conditional": ("conditional", "crisis"),
    "blocks": ("spacing", "crisis"),
    # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
    "paired_flat": ("parity", "crisis"),
    "paired_gap": ("spacing", "crisis"),
}


@dataclass
class Inputs:
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    initial: State
    opening: Vector
    migration: Migration
    schedule: Schedule | None
    risks: dict[int, Vector]
    errors: list[Pair]
    matched: bool = False
    # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
    entry: dict[int, dict[int, float]] | None = None
    # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
    forced_first: dict[int, list[int]] | None = None
    yearly_plans: dict[int, Schedule] | None = None


def composition(families: Families, year: int) -> Vector:
    # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
    ages = range(year - 1995, year - 1979)
    groups = [[sum(g) for g in families[a]] for a in ages]
    return [fmean(group[k] / sum(group) for group in groups) for k in range(5)]


def trial(
    inputs: Inputs,
    index: int,
    observe: Callable[[int, Cells, Families], None] | None = None,
    # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
    record: Callable[[int, Frame], None] | None = None,
    # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
    third: Third | None = None,
) -> Sample:
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    initial = inputs.initial
    plan = inputs.schedule
    if not plan and not inputs.risks:
        return simulate(initial, inputs.opening, inputs.migration, "benefit_now", [], index)
    seed = f"nativity72/{index}"
    first = Random(seed + "/first").binomialvariate
    sibling = Random(seed + "/siblings").binomialvariate
    draws = Random(seed + "/population").binomialvariate
    if not plan:
        draws = Random(f"nativity71/benefit_now/False/{index}/counts").binomialvariate
    shocks = (
        blocks(inputs.errors, Random(seed + "/errors").randrange)
        if inputs.errors
        else [(1.0, 1.0)] * len(YEARS)
    )
    # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
    reference = (
        trial(replace(inputs, schedule=None, matched=False), index) if inputs.matched else None
    )
    state = initial
    families = plan.families if plan else {}
    parity = inputs.opening
    past = flows(state.cells, state.before, 2015)
    results: list[Record] = []
    for y, shock in zip(YEARS, shocks, strict=True):
        # @spec SPEC-072#REQ-002 @adr ADR-046#DEC-002
        if inputs.risks:
            state = replace(state, rates=inputs.risks[y])
        if plan:
            # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
            # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
            fixed = inputs.forced_first[y] if inputs.forced_first is not None else None
            if fixed is not None and (reference or inputs.entry or plan.rule != "conditional"):
                raise ValueError("Incompatible first birth controls")
            if reference:
                # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
                i = y - 2016
                stock = reference.pyramid[i - 1] if i else initial.frame.residents
                fixed = integer_counts(
                    [stock[2 * a - 1] * plan.rates[min(45, max(19, a)), 0] for a in AGES],
                    int(reference.series["first"][i]),
                )
            # @spec SPEC-073#REQ-002 @adr ADR-047#DEC-002
            # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
            counts, families = family_year(
                inputs.yearly_plans[y] if inputs.yearly_plans is not None else plan,
                families,
                state.frame.residents,
                first,
                sibling,
                shock[0],
                fixed,
                entry=inputs.entry[y] if inputs.entry is not None else None,
                # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
                third=(y, third) if third else None,
            )
            # @spec SPEC-073#REQ-004 @adr ADR-047#DEC-004
            if observe is not None:
                observe(y, counts, families)
            state = step(state, inputs.migration[y], {}, (1.0, shock[1]), draws, births=counts)
            if plan.rule != "age":
                parity = composition(families, y)
        else:
            # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
            shift = signal("benefit_now", y, 30, 1, dict(trend=state.trend))
            state = step(
                state, inputs.migration[y], dict.fromkeys(state.cells, shift), shock, draws
            )
            current = flows(state.cells, state.before, y)
            parity = update(parity, past, current)
            past = current
        # @spec SPEC-074#REQ-003 @adr ADR-048#DEC-003
        if record is not None:
            record(y, state.frame)
        results.append((state.frame, state.cells, parity))
    result = pack(results)
    # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
    if reference and reference.series["first"] != result.series["first"]:
        raise ValueError("Unmatched first births")
    if plan and plan.rule == "age":
        # @spec SPEC-072#REQ-001 @adr ADR-046#DEC-001
        result.series = {k: v for k, v in result.series.items() if not k.startswith("p_")}
    return result


def verify(expected: list[dict[str, str]], current: list[Row]) -> None:
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    if expected != [{k: str(v) for k, v in row.items()} for row in current]:
        raise ValueError("SPEC-071 control drift")


def compare(job: tuple[str, Path]) -> dict[str, list[Row]]:
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    name, path = job
    rule, mode = ARMS[name]
    data = frames(load(DOCS / "swedish69.csv"))
    counts, exposure = hfd(path)
    initial = State(
        data[2014].residents,
        data[2015],
        counts[2015],
        learn(data, 2016, 1)[1],
        signals(2016, {}, data)["trend"],
    )
    migration = {y: (data[y].incoming, data[y].outgoing) for y in YEARS}
    previous = {y: f for y, f in data.items() if y <= 2015}
    schedule = None if rule == "original" else calibrate(previous, *history(path), rule)
    base, factors = fit(previous)
    # @spec SPEC-072#REQ-002 @adr ADR-046#DEC-002
    risks = {
        y: [project(q, f, y, mode) for q, f in zip(base, factors, strict=True)]
        for y in YEARS
        if mode != "recursive"
    }
    errors = []
    if name == "blocks":
        # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
        with (DOCS / "errors70.csv").open(encoding="utf-8") as file:
            errors = training(csv.DictReader(file), "benefit_now")
    # @spec SPEC-072#REQ-005 @adr ADR-046#DEC-005
    inputs = Inputs(
        initial,
        shares(exposure[2015], 2015),
        migration,
        schedule,
        risks,
        errors,
        name.startswith("paired_"),
    )
    samples = [trial(inputs, i) for i in range(1400)]
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    observed = pack([(data[y], counts[y], shares(exposure[y], y)) for y in YEARS])
    if rule == "age":
        observed.series = {k: v for k, v in observed.series.items() if not k.startswith("p_")}
    runs = samples[200:1200]
    ranks, bands = assess(observed, samples[:200], runs, samples[1200:], sum(initial.frame.born))
    accuracy, annual = precision(observed, runs)
    output: dict[str, list[Row]] = {}
    for key, rows in (
        ("ranks", ranks),
        ("bands", bands),
        ("accuracy", accuracy),
        ("annual", annual),
    ):
        output[key] = [dict(model=name, **r) for r in rows]
        if name == BASE:
            with (DOCS / f"{key}71.csv").open(encoding="utf-8") as file:
                verify([r for r in csv.DictReader(file) if r["model"] == BASE], output[key])
    # @spec SPEC-072#REQ-003 @adr ADR-046#DEC-003
    detail, summary = ledger(data, mean_path(runs))
    output["ledger"] = [dict(model=name, **r) for r in summary]
    if name == BASE:
        with (DOCS / "scb_adjustments72.csv").open(encoding="utf-8") as file:
            table = csv.reader(file)
            next(table)
            reconcile(
                [list(map(int, r)) for r in table], {r["year"]: r["residual"] for r in summary}
            )
        output["residuals"] = detail
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    report: list[Row] = []
    if name == "joint":
        report.extend(
            dict(
                rule="mortality",
                age=i // 2,
                sex=i % 2 + 1,
                order="",
                rate=q,
                factor=factors[i],
                missed="",
            )
            for i, q in enumerate(base)
        )
    if schedule and name in ("age", "parity", "joint", "conditional"):
        report.extend(
            dict(rule=rule, age=a, sex=2, order=k + 1, rate=r, factor="", missed=schedule.missed)
            for (a, k), r in schedule.rates.items()
        )
    output["fit"] = report
    return output


def main() -> None:
    # @spec SPEC-072#REQ-004 @adr ADR-046#DEC-004
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=False)
    output: dict[str, list[Row]] = {}
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        for report in executor.map(compare, [(name, args.archive) for name in ARMS]):
            for key, rows in report.items():
                output.setdefault(key, []).extend(rows)
    for name, rows in output.items():
        with (args.folder / f"{name}72.csv").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
