"""Bounded model selection on 2024 followed by a separate forward test."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
from typing import Any

from .flow_people import Config
from .sweden_check import trial

# @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
type Row = dict[str, Any]
TRAIN = range(101, 113)
TEST = range(201, 249)
CANDIDATES = ["original"] + [f"{p}-{a}" for p in ("lag", "fit") for a in (0.8, 1.0, 1.2)]
MARGINS = dict(
    born=0.05, deaths=0.10, immigrants=0.15, emigrants=0.15, young=0.15, middle=0.15, older=0.15
)


def targets(year: int, observations: list[int] | None = None) -> dict[str, float]:
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    if year == 2024 and observations is None:
        observations = [98451, 91268, 116197, 86449, 28310, 40656, 29481]
    elif year != 2025 or not observations:
        raise ValueError("use fixed training or separate evaluation data")
    return {k: x * 10000 / 10551707 for k, x in zip(MARGINS, observations, strict=True)}


def settings(case: str, seed: int, years: int) -> Config:
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    if case not in CANDIDATES:
        raise ValueError(case)
    rates = {}
    scale = 1.0
    if case != "original":
        profile, value = case.split("-")
        scale = float(value)
        incoming, outgoing = (0.009, 0.007) if profile == "lag" else (0.011, 0.0082)
        rates = dict(die=0.0016, immigrate=incoming, emigrate=outgoing)
    return Config(
        population=10000,
        seed=seed,
        years=years,
        ticks=4,
        clock="continuous",
        opening="SE2024",
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        ancestry=False,
        family={},
        stopping={},
        rates=rates,
        opening_shift=int(case != "original"),
        attempt_scale=scale,
    )


def simulate(job: tuple[str, int, int]) -> Row:
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    case, seed, years = job
    cfg = settings(case, seed, years)
    result = trial((cfg.population, years, seed, case), config=cfg, last_year=True)
    age = [int(result[f"age{k}"]) for k in range(15, 50, 5)]
    return dict(
        case=case,
        seed=seed,
        year=2023 + years,
        **{k: result[k] for k in ("born", "deaths", "immigrants", "emigrants")},
        young=sum(age[:3]),
        middle=age[3],
        older=sum(age[4:]),
    )


def choose(rows: list[Row]) -> tuple[str, dict[str, float]]:
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    expected = {(c, s, 2024) for c in CANDIDATES for s in TRAIN}
    if (
        len(rows) != len(expected)
        or {(r["case"], int(r["seed"]), int(r["year"])) for r in rows} != expected
    ):
        raise ValueError("training requires exactly the registered 2024 trials")
    reference = targets(2024)
    scores = {}
    for case in CANDIDATES:
        sample = [r for r in rows if r["case"] == case]
        scores[case] = mean(
            ((mean(float(r[key]) for r in sample) - goal) / (goal * MARGINS[key])) ** 2
            for key, goal in reference.items()
        )
    return min(scores, key=lambda c: scores[c]), scores


def assess(values: list[float], goal: float, margin: float) -> Row:
    # @spec SPEC-048#REQ-002 @adr ADR-022#DEC-002
    if len(values) < 2 or goal <= 0 or margin <= 0:
        raise ValueError("need repetitions and positive reference and margin")
    avg, sd = mean(values), stdev(values)
    se = sd / sqrt(len(values))
    error = abs(avg - goal)
    limit = goal * margin
    status = "uncertain"
    if error + 2 * se <= limit:
        status = "pass"
    elif error - 2 * se > limit:
        status = "miss"
    return dict(avg=avg, goal=goal, sd=sd, se=se, error=error, limit=limit, status=status)


def run(path: Path, jobs: list[tuple[str, int, int]], workers: int) -> list[Row]:
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    with (
        path.open("x", encoding="utf-8", newline="") as stream,
        ProcessPoolExecutor(workers) as pool,
    ):
        rows = list(pool.map(simulate, jobs))
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
        return rows


def main() -> None:
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("training", type=Path)
    parser.add_argument("--forward", type=Path)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--observed", type=int, nargs=7)
    args = parser.parse_args()
    if not args.forward:
        if args.observed:
            parser.error("observations are for evaluation only")
        rows = run(args.training, [(c, s, 1) for c in CANDIDATES for s in TRAIN], args.workers)
        print(choose(rows))
        return
    # @spec SPEC-048#REQ-002 @adr ADR-022#DEC-002
    with args.training.open(encoding="utf-8") as stream:
        winner, _ = choose(list(csv.DictReader(stream)))
    print("Frozen:", winner, flush=True)
    if not args.observed:
        run(args.forward, [(winner, s, 2) for s in TEST], args.workers)
        return
    with args.forward.open(encoding="utf-8") as stream:
        data = list(csv.DictReader(stream))
    if [(r["case"], int(r["year"]), int(r["seed"])) for r in data] != [
        (winner, 2025, s) for s in TEST
    ]:
        raise ValueError("invalid test partition")
    reference = targets(2025, args.observed)
    checks = {
        k: assess([float(r[k]) for r in data], goal, MARGINS[k]) for k, goal in reference.items()
    }
    for key, result in checks.items():
        print(key, result)
    baseline = abs(targets(2024)["born"] - reference["born"])
    print("All within margins:", all(x["status"] == "pass" for x in checks.values()))
    print("Beat persistence on births:", checks["born"]["error"] < baseline)


if __name__ == "__main__":
    main()
