"""Swedish 2022 sibling decision counterchecks, with and without fixed first births."""

import argparse
import csv
from collections import defaultdict
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from math import isfinite
from pathlib import Path
from statistics import fmean

from .audit_population import reference_tables
from .backtest import Row
from .chance_accuracy import precision
from .chance_panel import hfd, pack, shares
from .chance_score import YEARS, Sample, assess, mean_path
from .cohort_path import Vector, frames
from .controls_panel import Inputs, trial, verify
from .entry_panel import prepare
from .historical_bridge import DOCS, load
from .pressure_budget import Factors, Scenario, budget
from .pressure_data import calendar, save
from .pressure_effects import Draws, effects, factorial
from .register_ledger import ledger
from .sibling_risk import AGES, Third, integer_counts
from .turning_data import Cells

# @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
ARMS = {name: Scenario(channels="" if name == "base" else name) for name in factorial()}
ARMS.update(
    tight=Scenario(buffer=0.1),
    wide=Scenario(buffer=0.3),
    debt_free=Scenario(debt=0),
    high_debt=Scenario(debt=4),
    new=Scenario(rate="new"),
    earlier=Scenario(lag=12),
    placebo=Scenario(lag=0),
    power2019=Scenario(power_base=2019),
    half=Scenario(strength=0.5),
    free_base=Scenario(channels=""),
    free_joint=Scenario(),
)


def adjusted(rates: Cells, factors: Factors) -> Cells:
    # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
    if not all(0 <= x <= 1 for x in factors):
        raise ValueError("Invalid sibling change")
    return {(a, k): q * factors[min(k, 3) - 1] if k else q for (a, k), q in rates.items()}


def fixed_counts(values: Vector) -> list[int]:
    # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
    if any(not isfinite(n) or n < 0 for n in values) or abs(sum(values) - round(sum(values))) > 0.1:
        raise ValueError("Invalid first births")
    return integer_counts(values, round(sum(values)))


def outcomes(path: Sample, locked: bool) -> Sample:
    # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
    series = path.series.copy()
    series["siblings"] = [
        sum(c) for c in zip(series["second"], series["third"], series["later"], strict=True)
    ]
    if locked:
        del series["first"]
    return Sample(series, path.pyramid)


def read(name: str) -> list[Row]:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    with (DOCS / name).open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


def configure(name: str, path: Path) -> tuple[Inputs, list[Row], list[Row]]:
    # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
    inputs, _ = prepare(("PEHD", path))
    plan = inputs.schedule
    if not plan or plan.rule != "conditional":
        raise ValueError("Wrong baseline")
    locked = not name.startswith("free_")
    if locked:
        counts, _ = reference_tables(path)
        fixed = {y: fixed_counts([counts[y][a, 0] for a in AGES]) for y in YEARS}
        inputs = replace(inputs, entry=None, forced_first=fixed)
    # @spec SPEC-075#REQ-002 @adr ADR-049#DEC-002
    cfg = ARMS[name]
    months = calendar(read("monthly75.csv"))
    homes = read("households75.csv")
    plans = {}
    margins: list[Row] = []
    factors = []
    for y in YEARS:
        mult, records = budget(cfg, months, homes, y)
        plans[y] = replace(plan, rates=adjusted(plan.rates, mult))
        margins.extend(dict(model=name, **r) for r in records)
        factors.append(
            dict(
                model=name,
                year=y,
                fixed_first=sum(fixed[y]) if locked else None,
                second=mult[0],
                third=mult[1],
                later=mult[2],
            )
        )
    return replace(inputs, yearly_plans=plans), margins, factors


def results(runs: list[Sample], actual: Sample, start: int = 2022) -> tuple[list[Row], Draws]:
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
    # @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
    draws: Draws = {}
    rows = []
    for key in ("second", "third", "later", "siblings"):
        for i, y in enumerate(YEARS):
            values = [s.series[key][i] for s in runs]
            obs = actual.series[key][i]
            rows.append(
                dict(
                    metric=key, year=y, mean=fmean(values), observed=obs, error=fmean(values) - obs
                )
            )
            if y >= start:
                draws[key, str(y)] = values
        draws[key, "2022-24"] = [sum(s.series[key][-3:]) for s in runs]
    return rows, draws


def compare(job: tuple[str, Path]) -> tuple[dict[str, list[Row]], Draws]:
    # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
    name, path = job
    inputs, margins, factors = configure(name, path)
    return evaluate(name, path, inputs, margins, factors)


def evaluate(
    name: str,
    path: Path,
    inputs: Inputs,
    margins: list[Row],
    factors: list[Row],
    start: int = 2022,
    # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
    factory: Callable[[int], Third] | None = None,
) -> tuple[dict[str, list[Row]], Draws]:
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
    # @spec SPEC-075#REQ-003 @adr ADR-049#DEC-003
    locked = inputs.forced_first is not None
    samples = []
    for i in range(1400):
        # @spec SPEC-077#REQ-003 @adr ADR-051#DEC-003
        sample = trial(inputs, i, third=factory(i) if factory else None)
        if locked and sample.series["first"] != [r["fixed_first"] for r in factors]:
            raise ValueError("First births changed")
        samples.append(outcomes(sample, locked))
    # @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
    data = frames(load(DOCS / "swedish69.csv"))
    counts, exposure = hfd(path)
    original = pack([(data[y], counts[y], shares(exposure[y], y)) for y in YEARS])
    if locked and any(
        abs(r["fixed_first"] - v) > 0.1
        for r, v in zip(factors, original.series["first"], strict=True)
    ):
        raise ValueError("First births disagree across HFD layouts")
    actual = outcomes(original, locked)
    runs = samples[200:1200]
    ranks, bands = assess(
        actual, samples[:200], runs, samples[1200:], sum(inputs.initial.frame.born)
    )
    accuracy, annual = precision(actual, runs)
    _, balance = ledger(data, mean_path(runs))
    summary, draws = results(runs, actual, start)
    output = {"margins": margins, "factors": factors}
    for key, rows in (
        ("ranks", ranks),
        ("bands", bands),
        ("accuracy", accuracy),
        ("annual", annual),
        ("ledger", balance),
        ("siblings", summary),
    ):
        if name == "free_base" and key != "siblings":
            verify(
                [r for r in read(key + "73.csv") if r["model"] == "PEHD"],
                [dict(model="PEHD", **r) for r in rows if r.get("metric") != "siblings"],
            )
        output[key] = [dict(model=name, **r) for r in rows]
    return output, draws


def main() -> None:
    # @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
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
            ARMS, executor.map(compare, [(n, args.archive) for n in ARMS]), strict=True
        ):
            for key, values in result.items():
                tables[key].extend(values)
            paths[name] = draws
            print(name, flush=True)
    tables["effects"] = effects(paths)
    for key, rows in tables.items():
        save(args.folder / f"{key}75.csv", rows)


if __name__ == "__main__":
    main()
