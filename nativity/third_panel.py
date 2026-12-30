"""Swedish third-birth delay and stop counterfactuals."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from math import sqrt
from pathlib import Path
from random import Random
from statistics import fmean, stdev

from .backtest import Row
from .chance_score import YEARS
from .cohort_path import Vector
from .controls_panel import verify
from .pandemic import Move, shift
from .pandemic_panel import prepare
from .pressure_data import save
from .pressure_effects import Draws
from .pressure_panel import evaluate, read
from .sibling_risk import Third
from .third_data import calendars, signal
from .third_queue import Queue


@dataclass(frozen=True)
class Case:
    # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
    control: str = "both"
    pulse: int = 2022
    strength: float = 0.4
    wait: int = 3
    release: float = 0.0
    group: str = "100"
    lag: int = 9
    early: bool = False


# @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
CASES = {
    "both": Case(pulse=0, strength=0),
    "pulse_wait1": Case(strength=0, wait=1, release=1),
    "pulse_wait2": Case(strength=0, wait=2, release=1),
    "pulse_stop": Case(strength=0),
    "ki_wait1": Case(pulse=0, wait=1, release=1),
    "ki_wait2": Case(pulse=0, wait=2, release=1),
    "ki_stop": Case(pulse=0),
    "wait1": Case(wait=1, release=1),
    "wait2": Case(wait=2, release=1),
    "mixed": Case(wait=2, release=0.5),
    "wait3": Case(release=1),
    "stop": Case(),
    "early": Case(pulse=0, strength=0, early=True),
    "early_ki": Case(pulse=0, early=True),
    "placebo": Case(pulse=2018, strength=0),
    "half": Case(strength=0.2),
    "double": Case(strength=0.8),
    "young": Case(group="302"),
    "older": Case(group="303"),
    "lag12": Case(lag=12),
    # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
    "RIHM": Case("RIHM", 0, 0),
    "no_pandemic": Case("RIHM", 0),
    "base_both": Case("base_both", 0, 0),
    "no_cost": Case("base_both"),
    "free_both": Case("free_both", 0, 0),
    "free_stop": Case("free_both"),
    "free_wait2": Case("free_both", wait=2, release=1),
}


def shocks(name: str, series: dict[int, float]) -> list[Row]:
    # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
    case = CASES[name]
    rows = []
    for y in YEARS:
        gap = signal(series, y, case.lag)
        pulse = 0.08 if case.pulse == y else 0.0
        ki = gap * case.strength
        rows.append(
            dict(
                model=name,
                year=y,
                control=case.control,
                group=case.group,
                lag=case.lag,
                gap=gap,
                pulse=pulse,
                ki=ki,
                divert=pulse + (1 - pulse) * ki,
                wait=case.wait,
                release=case.release,
                early=int(case.early),
            )
        )
    return rows


def compare(job: tuple[str, Path]) -> tuple[dict[str, list[Row]], Draws]:
    # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
    name, path = job
    case = CASES[name]
    inputs, factors = prepare(case.control, path)
    rows = shocks(name, calendars(read("uncertainty77.csv"))[case.group])
    shares = {r["year"]: r["divert"] for r in rows}
    # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
    if case.early:
        base = inputs.schedule
        if not base or not inputs.yearly_plans:
            raise ValueError("Missing prior")
        inputs = replace(
            inputs,
            yearly_plans={
                y: shift(base, plan, y, Move(thirds=True))
                for y, plan in inputs.yearly_plans.items()
            },
        )
    records = []

    def factory(index: int) -> Third:
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        queue = Queue(
            shares, case.wait, case.release, Random(f"nativity77/{index}").binomialvariate
        )
        if 200 <= index < 1200:
            records.append(queue.stats)
        return queue.draw

    # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
    tables, draws = evaluate(name, path, inputs, [], factors, 2016, factory)
    del tables["margins"], tables["factors"]
    if name == case.control:
        for key, data in tables.items():
            verify([r for r in read(key + "76.csv") if r["model"] == name], data)
    tables["shocks"] = rows
    keys = ["new_wait", "new_stop", "returned", "exit", "waiting", "stopped"]
    tables["queue"] = [
        dict(model=name, year=y, **{k: fmean(s.get((y, k), 0) for s in records) for k in keys})
        for y in YEARS
    ]
    return tables, draws


def contrast(values: Vector, base: Vector) -> tuple[float, float]:
    # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
    diff = [a - b for a, b in zip(values, base, strict=True)]
    return fmean(diff), stdev(diff) / sqrt(len(diff))


def check_censoring(delay: Draws, stop: Draws) -> None:
    # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
    if delay != stop:
        raise ValueError("Observable paths diverged before first return")


def main() -> None:
    # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=False)
    tables: dict[str, list[Row]] = defaultdict(list)
    paths = {}
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        for name, (result, draws) in zip(
            CASES, executor.map(compare, [(n, args.archive) for n in CASES]), strict=True
        ):
            for key, rows in result.items():
                tables[key].extend(rows)
            paths[name] = draws
            print(name, flush=True)
    check_censoring(paths["wait3"], paths["stop"])
    for name, draws in paths.items():
        control = CASES[name].control
        for (metric, period), values in draws.items():
            change, se = contrast(values, paths[control][metric, period])
            tables["paired"].append(
                dict(
                    model=name, control=control, metric=metric, period=period, change=change, se=se
                )
            )
    for key, rows in tables.items():
        save(args.folder / f"{key}77.csv", rows)


if __name__ == "__main__":
    main()
