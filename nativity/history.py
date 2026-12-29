"""Swedish household calibration and conditional versus free migration."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean

from .backtest import Row, Series, source
from .calibration import MARGINS, assess
from .flow_events import World
from .flow_people import Config
from .migration import OPENING
from .sweden import load

# @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
TRAIN = range(301, 309)
TEST = range(401, 417)
GRID = (0.18, 0.36, 0.78)
N = 5000
KEYS = ("born", "deaths", "immigrants", "emigrants")


def rates(data: Series) -> dict[str, float]:
    # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
    weights = sum(r["population"] * max(1.0, 2 ** ((r["age"] + 0.5 - 45) / 8)) for r in load(2012))
    denom = sum(data[y - 1][0] for y in range(2012, 2016))
    return dict(
        die=data[2011][2] / weights,
        immigrate=sum(data[y][3] or 0 for y in range(2012, 2016)) / denom,
        emigrate=sum(data[y][4] or 0 for y in range(2012, 2016)) / denom,
    )


def run(job: tuple[int, float, str, int, dict[str, float]], *, ancestry: bool = False) -> list[Row]:
    # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
    seed, attempt, mode, years, base = job
    cfg = Config(
        start=2012,
        years=years,
        ticks=4,
        clock="continuous",
        seed=seed,
        population=N,
        opening="SE2012",
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        ancestry=ancestry,
        opening_shift=1,
        family={},
        stopping={},
        rates=base | dict(attempt=attempt),
        migration=mode,
    )
    w = World(cfg)
    records = []
    for y in range(2012, 2012 + years):
        row: Row = dict(seed=seed, year=y, attempt=attempt, mode=mode)
        stock = len(w.people)
        for _ in range(cfg.ticks):
            w.tick()
            for k in (*KEYS, "migration_fallback", "attempts", "first", "siblings"):
                row[k] = row.get(k, 0) + w.events[k]
        row["population"] = len(w.people)
        if stock + row["born"] - row["deaths"] + row["immigrants"] - row["emigrants"] != len(
            w.people
        ):
            raise ValueError("unbalanced stock")
        records.append(row)
    return records


def pick(rows: list[Row], data: Series) -> tuple[float, dict[float, float]]:
    # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
    expected = {(s, a, y, "given") for s in TRAIN for a in GRID for y in range(2012, 2016)}
    if (
        len(rows) != len(expected)
        or {(int(r["seed"]), float(r["attempt"]), int(r["year"]), r["mode"]) for r in rows}
        != expected
    ):
        raise ValueError("training requires the registered partition")
    loss = {
        a: mean(
            abs(
                mean(
                    int(r["born"]) for r in rows if int(r["year"]) == y and float(r["attempt"]) == a
                )
                - data[y][1] * N / OPENING
            )
            for y in range(2012, 2016)
        )
        for a in GRID
    }
    return min(GRID, key=lambda a: loss[a]), loss


def report(rows: list[Row], data: Series, winner: float) -> None:
    # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
    expected = {
        (s, m, y, winner) for s in TEST for m in ("free", "given") for y in range(2012, 2024)
    }
    if (
        len(rows) != len(expected)
        or {(int(r["seed"]), r["mode"], int(r["year"]), float(r["attempt"])) for r in rows}
        != expected
    ):
        raise ValueError("invalid test partition")
    for start in (2016, 2020):
        years = range(start, start + 4)
        print(
            start,
            "persistence MAE",
            mean(abs(data[y][1] - data[2015][1]) for y in years) * N / OPENING,
        )
        for mode in ("free", "given"):
            sample = [r for r in rows if int(r["year"]) in years and r["mode"] == mode]
            for j, k in enumerate(KEYS, 1):
                if mode == "given" and j >= 3:
                    continue
                actual = {y: (data[y][j] or 0) * N / OPENING for y in years}
                values = [mean(float(r[k]) for r in sample if int(r["seed"]) == s) for s in TEST]
                result = assess(values, mean(actual.values()), MARGINS[k])
                annual = mean(
                    abs(mean(float(r[k]) for r in sample if int(r["year"]) == y) - actual[y])
                    for y in years
                )
                print(
                    mode,
                    k,
                    result["status"],
                    "mean target 2SE MAE",
                    *(
                        round(v, 3)
                        for v in (mean(values), result["goal"], 2 * result["se"], annual)
                    ),
                )


def main() -> None:
    # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("train", type=Path)
    parser.add_argument("--test", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--pooled", action="store_true")
    args = parser.parse_args()
    if args.pooled and (not args.test or args.report):
        parser.error("pooled requires a separate --test output")
    data = source()
    base = rates(data)
    print("rates", base, flush=True)
    jobs = [(s, a, "given", 4, base) for a in GRID for s in TRAIN]
    if args.test:
        with args.train.open(encoding="utf-8") as stream:
            winner, loss = pick(list(csv.DictReader(stream)), data)
        print("frozen", winner, loss, flush=True)
        if args.report:
            with args.test.open(encoding="utf-8") as stream:
                report(list(csv.DictReader(stream)), data, winner)
            return
        modes = ("pooled",) if args.pooled else ("free", "given")
        jobs = [(s, winner, m, 12, base) for s in TEST for m in modes]
    elif args.report:
        parser.error("report needs a test file")
    path = args.test or args.train
    path.parent.mkdir(parents=True, exist_ok=True)
    with (
        path.open("x", encoding="utf-8", newline="") as stream,
        ProcessPoolExecutor(args.workers) as pool,
    ):
        results = [row for block in pool.map(run, jobs) for row in block]
        writer = csv.DictWriter(stream, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    if not args.test:
        print(pick(results, data))


if __name__ == "__main__":
    main()
