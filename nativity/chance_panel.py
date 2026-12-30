"""Run a frozen Swedish Monte Carlo comparison. Inputs remain local."""

import argparse
import csv
from math import isclose
from pathlib import Path
from random import Random
from statistics import fmean
from zipfile import ZipFile

from .backtest import Row
from .chance_accuracy import precision
from .chance_path import Pair, State, blocks, step, training, women
from .chance_score import YEARS, Sample, assess
from .cohort_path import Frame, Vector, frames, learn
from .historical_bridge import DOCS, load
from .turning_data import Cells, Grid
from .turning_panel import signals
from .turning_signals import signal

# @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
type Record = tuple[Frame, Cells, Vector]
type Migration = dict[int, tuple[Vector, Vector]]


def hfd(path: Path) -> tuple[Grid, Grid]:
    # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
    counts: Grid = {}
    exposure: Grid = {}
    with ZipFile(path) as archive:
        for name, grid in (("SWEbirthsRRbo.txt", counts), ("SWEexposRRpa.txt", exposure)):
            for line in archive.read(name).decode("utf-8-sig").splitlines()[3:]:
                v = line.split()
                if not v or not 2015 <= int(v[0]) <= 2024:
                    continue
                y, a = int(v[0]), int(v[1].strip("+-"))
                for i, n in enumerate(v[-5:], int(grid is counts)):
                    cells = grid.setdefault(y, {})
                    if (a, i) in cells or float(n) < 0:
                        raise ValueError("Invalid Swedish data")
                    cells[a, i] = float(n)
    for year in range(2015, 2025):
        if len(counts[year]) != 220 or len(exposure[year]) != 220:
            raise ValueError("Incomplete Swedish data")
    return counts, exposure


def shares(exposure: Cells, year: int) -> Vector:
    # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
    ages = range(year - 1995, year - 1979)
    return [
        fmean(exposure[a, k] / sum(exposure[a, j] for j in range(5)) for a in ages)
        for k in range(5)
    ]


def flows(cells: Cells, stock: Vector, year: int) -> Vector:
    # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
    ages = range(year - 1995, year - 1979)
    return [fmean(cells[a, k] / women(stock, a) for a in ages) for k in range(1, 5)]


def update(previous: Vector, old: Vector, new: Vector) -> Vector:
    # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
    moves = [0.0, *((x + y) / 2 for x, y in zip(old, new, strict=True)), 0.0]
    result = [p + moves[i] - moves[i + 1] for i, p in enumerate(previous)]
    if not isclose(sum(result), 1) or min(result) < 0:
        raise ValueError("Invalid parity shares")
    return result


def pack(records: list[Record]) -> Sample:
    # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
    result = Sample({}, [])
    for f, cells, parity in records:
        orders = [0.0] * 4
        for (_, k), count in cells.items():
            orders[min(k, 4) - 1] += count
        if abs(sum(orders) - sum(f.born)) > 0.1:
            raise ValueError("Inconsistent birth totals")
        measures = dict(
            population=sum(f.residents),
            born=sum(f.born),
            deaths=sum(f.deaths),
            first=orders[0],
            second=orders[1],
            third=orders[2],
            later=orders[3],
        )
        measures.update({f"p_{i}": 100 * x for i, x in enumerate(parity)})
        for key, val in measures.items():
            result.series.setdefault(key, []).append(val)
        result.pyramid.append(f.residents)
    return result


def simulate(
    initial: State,
    starting: Vector,
    migration: Migration,
    rule: str,
    residuals: list[Pair],
    index: int,
) -> Sample:
    # @spec SPEC-071#REQ-002 @adr ADR-045#DEC-002
    seed = f"nativity71/{rule}/{bool(residuals)}/{index}"
    draw = Random(seed + "/counts").binomialvariate
    shocks = (
        blocks(residuals, Random(seed + "/blocks").randrange)
        if residuals
        else [(1.0, 1.0)] * len(YEARS)
    )
    state, parity = initial, starting
    old = flows(state.cells, state.before, 2015)
    results: list[Record] = []
    for y, shock in zip(YEARS, shocks, strict=True):
        # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
        shift = signal(rule, y, 30, 1, dict(trend=state.trend))
        shifts = dict.fromkeys(state.cells, shift)
        state = step(state, migration[y], shifts, shock, draw)
        # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
        new = flows(state.cells, state.before, y)
        parity = update(parity, old, new)
        old = new
        results.append((state.frame, state.cells, parity))
    return pack(results)


def experiment(path: Path) -> dict[str, list[Row]]:
    # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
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
    opening = shares(exposure[2015], 2015)
    observed = pack([(data[y], counts[y], shares(exposure[y], y)) for y in YEARS])
    # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
    checks: list[Row] = []
    for y in YEARS:
        f = data[y]
        gap = (
            sum(f.residents)
            - sum(data[y - 1].residents)
            - sum(f.born)
            + sum(f.deaths)
            - sum(f.incoming)
            + sum(f.outgoing)
        )
        checks.append(
            dict(year=y, register_gap=gap, order_gap=sum(f.born) - sum(counts[y].values()))
        )
    output = {"checks": checks, "bands": [], "ranks": [], "accuracy": [], "annual": []}
    # @spec SPEC-071#REQ-002 @adr ADR-045#DEC-002
    with (DOCS / "errors70.csv").open(encoding="utf-8") as file:
        errors = list(csv.DictReader(file))
    for rule in ("benefit_now", "age"):
        for history in ([], training(errors, rule)):
            name = rule + ("_blocks" if history else "_counts")
            # @spec SPEC-071#REQ-001 @adr ADR-045#DEC-001
            for y in YEARS:
                if len({signal(rule, y, a, k, {}) for a, k in initial.cells}) != 1:
                    raise ValueError("Expected common shifts during comparison")
            samples = [simulate(initial, opening, migration, rule, history, i) for i in range(1400)]
            # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
            runs = samples[200:1200]
            ranks, bands = assess(
                observed, samples[:200], runs, samples[1200:], sum(data[2015].born)
            )
            # @spec SPEC-071#REQ-005 @adr ADR-045#DEC-005
            accuracy, annual = precision(observed, runs)
            for key, rows in (
                ("ranks", ranks),
                ("bands", bands),
                ("accuracy", accuracy),
                ("annual", annual),
            ):
                output[key].extend(dict(model=name, **r) for r in rows)
    return output


def main() -> None:
    # @spec SPEC-071#REQ-004 @adr ADR-045#DEC-004
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=False)
    for name, rows in experiment(args.archive).items():
        with (args.folder / f"{name}71.csv").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
