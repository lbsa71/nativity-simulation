"""Fit frozen training moments, replay factorial contrasts or restart at fresh SCB margins."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
from statistics import mean

from .age_panel import SEEDS, SIZE, Row, scenarios, trial
from .migration import OPENING
from .parity import ORDERS, loss, update
from .parity_inputs import SOURCE

# @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
type Job = tuple[int, str, int, str, list[float] | None]


def targets(rows: list[Row]) -> list[float]:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    train = [r for r in rows if r["age"] == "TOTAL" and 2013 <= int(r["year"]) <= 2015]
    if sorted(int(r["year"]) for r in train) != [2013, 2014, 2015]:
        raise ValueError("Incomplete training window")
    return [mean(float(r[k]) for r in train) for k in ORDERS]


def run(job: Job) -> list[Row]:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    seed, case, start, variant, factors = job
    rows = trial(
        (seed, case),
        start=start,
        end=2015 if variant == "train" else 2024,
        factors=factors,
        no_attempts=variant == "empty",
        track=True,
    )
    for row in rows:
        row.update(start=start, variant=variant)
    return rows


def train(pool: ProcessPoolExecutor) -> list[Row]:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    with SOURCE.open() as stream:
        target = targets(list(csv.DictReader(stream)))
    factors = [1.0] * 4
    history = []
    for i in range(6):
        jobs: list[Job] = [(s, "DPB", 2012, "train", factors) for s in range(801, 813)]
        sample = [r for rows in pool.map(run, jobs) for r in rows if r["year"] >= 2013]
        sim = [mean(r[k] for r in sample) * OPENING / SIZE for k in ORDERS]
        row: Row = dict(round=i, loss=loss(target, sim))
        for name, values in (("factor", factors), ("target", target), ("sim", sim)):
            row.update({name + "_" + k: v for k, v in zip(ORDERS, values, strict=True)})
        history.append(row)
        print(i, row["loss"], factors, flush=True)
        factors = update(factors, target, sim)
    return history


def select(path: Path) -> list[float]:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    with path.open() as stream:
        history = list(csv.DictReader(stream))
    if [int(r["round"]) for r in history] != list(range(6)):
        raise ValueError("Incomplete fit")
    best = min(history, key=lambda r: float(r["loss"]))
    return [float(best["factor_" + k]) for k in ORDERS]


def jobs_for(mode: str, factors: list[float]) -> list[Job]:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    if mode == "replay":
        return [(s, c, 2012, "fit", factors) for s, c in product(SEEDS, scenarios())]
    return [
        (s, "DPB", start, v, None if v == "original" else factors)
        for s in SEEDS
        for start in (2012, 2016, 2020)
        for v in ("original", "empty" if start == 2012 else "fit")
    ]


def main() -> None:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("fit", "replay", "restarts"))
    parser.add_argument("output", type=Path)
    parser.add_argument("--fit", type=Path, default=Path("docs/training61.csv"))
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.output.parent.mkdir(exist_ok=True, parents=True)
    with (
        ProcessPoolExecutor(args.workers) as pool,
        args.output.open("x", encoding="utf-8", newline="") as stream,
    ):
        if args.mode == "fit":
            batches = iter([train(pool)])
        else:
            jobs = jobs_for(args.mode, select(args.fit))
            batches = iter(pool.map(run, jobs))
        for i, rows in enumerate(batches, 1):
            if i == 1:
                out = csv.DictWriter(stream, fieldnames=list(rows[0]))
                out.writeheader()
            out.writerows(rows)
            if i % 12 == 0:
                stream.flush()
                print(i, "runs", flush=True)


if __name__ == "__main__":
    main()
