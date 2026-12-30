"""Replay sibling timing controls and score them against the Swedish series."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from math import sqrt
from pathlib import Path
from statistics import fmean, stdev

from .backtest import Row
from .controls_panel import Inputs, verify
from .pandemic import Move, shift
from .pandemic_work import OTHERS, PARENTS, retrieve, windows, workplace
from .pressure_data import save
from .pressure_effects import Draws
from .pressure_panel import adjusted, configure, evaluate, read


@dataclass(frozen=True)
class Scenario:
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
    control: str = "RIHM"
    move: Move | None = None
    work: float = 0.0
    lag: int = 9
    start: int = 10
    series: tuple[float, ...] = PARENTS


# @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
ARMS = {
    "RIHM": Scenario(),
    "move": Scenario(move=Move()),
    "pulse": Scenario(move=Move(pulse=True)),
    "only20": Scenario(move=Move(include_peak=False)),
    "only21": Scenario(move=Move(include_early=False)),
    "placebo": Scenario(move=Move(peak=2018)),
    "thirds": Scenario(move=Move(thirds=True)),
    "half": Scenario(move=Move(0.075)),
    "double": Scenario(move=Move(0.30)),
    # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
    "work": Scenario(work=0.5),
    "lag12": Scenario(work=0.5, lag=12),
    "july": Scenario(work=0.5, start=7),
    "others": Scenario(work=0.5, series=OTHERS),
    "full": Scenario(work=1.0),
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
    "both": Scenario(move=Move(), work=0.5),
    "half_work": Scenario(move=Move(0.075), work=0.5),
    "base": Scenario("base"),
    "base_move": Scenario("base", Move()),
    "base_work": Scenario("base", work=0.5),
    "base_both": Scenario("base", Move(), 0.5),
    "free_joint": Scenario("free_joint"),
    "free_both": Scenario("free_joint", Move(), 0.5),
}


def prepare(name: str, path: Path) -> tuple[Inputs, list[Row]]:
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
    arm = ARMS[name]
    inputs, _, factors = configure(arm.control, path)
    if not inputs.schedule or not inputs.yearly_plans or inputs.errors:
        raise ValueError("Expected fixed historical schedule")
    plans = {}
    for y, plan in inputs.yearly_plans.items():
        # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
        f = workplace(arm.series, y, arm.lag, arm.start, arm.work)
        current = replace(plan, rates=adjusted(plan.rates, (f, f, f)))
        # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
        plans[y] = shift(inputs.schedule, current, y, arm.move) if arm.move else current
    return replace(inputs, yearly_plans=plans), factors


def compare(job: tuple[str, Path]) -> tuple[dict[str, list[Row]], Draws]:
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
    name, path = job
    inputs, factors = prepare(name, path)
    tables, draws = evaluate(name, path, inputs, [], factors, 2020)
    del tables["margins"], tables["factors"]
    if name == ARMS[name].control:
        for key, rows in tables.items():
            verify([r for r in read(key + "75.csv") if r["model"] == name], rows)
    return tables, draws


def paired(paths: dict[str, Draws]) -> list[Row]:
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
    terms = {n: [(n, 1), (ARMS[n].control, -1)] for n in paths if n != ARMS[n].control}
    terms["interaction"] = [("both", 1), ("move", -1), ("work", -1), ("RIHM", 1)]
    if "base_both" in paths:
        terms["cost_interaction"] = [("both", 1), ("RIHM", -1), ("base_both", -1), ("base", 1)]
    rows = []
    for name, parts in terms.items():
        for key in dict.fromkeys(k for k, _ in paths["RIHM"]):
            changes = {}
            for y in range(2020, 2025):
                vectors = [paths[n][key, str(y)] for n, _ in parts]
                changes[str(y)] = [
                    sum(x * c for x, (_, c) in zip(v, parts, strict=True))
                    for v in zip(*vectors, strict=True)
                ]
            changes["total"] = [sum(v) for v in zip(*changes.values(), strict=True)]
            changes["drop"] = [a - b for a, b in zip(changes["2021"], changes["2022"], strict=True)]
            for period, v in changes.items():
                rows.append(
                    dict(
                        model=name,
                        metric=key,
                        period=period,
                        change=fmean(v),
                        se=stdev(v) / sqrt(len(v)),
                    )
                )
    return rows


def main() -> None:
    # @spec SPEC-076#REQ-003 @adr ADR-050#DEC-003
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
    tables["paired"] = paired(paths)
    for key, rows in tables.items():
        save(args.folder / f"{key}76.csv", rows)
    # @spec SPEC-076#REQ-002 @adr ADR-050#DEC-002
    save(args.folder / "work76.csv", windows())
    save(args.folder / "months76.csv", retrieve())


if __name__ == "__main__":
    main()
