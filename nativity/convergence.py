"""Paired sensitivity to one-time opening differences, over common calendar blocks."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from math import isfinite, sqrt
from pathlib import Path
from statistics import mean, median, stdev
from typing import Any

from .flow_events import World
from .flow_people import Config

# @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
type Row = dict[str, Any]
CASES = ("base", "young", "old", "poor", "rich", "low", "high")
SEEDS = range(501, 517)
BLOCK = 30
HORIZON = 240
SIZE = 500
TICKS = 4


def trial(job: tuple[int, str]) -> list[Row]:
    # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
    seed, case = job
    cfg = Config(
        population=SIZE,
        start=2024,
        ticks=TICKS,
        years=HORIZON,
        seed=seed,
        opening="SE2024",
        opening_variant=case,
        ancestry=True,
        family={},
        stopping={},
        rates={"immigrate": 0, "emigrate": 0},
        clock="continuous",
        warmup="deaths",
        warmup_limit=HORIZON,
    )
    w = World(cfg)
    assert w.burn
    depth = dict.fromkeys(w.people, 0)
    adults = [p for p in w.people.values() if w.time - p.born >= 18]
    initial = dict(
        initial_age=mean(w.time - p.born for p in w.people.values()),
        initial_savings=mean(p.savings for p in adults),
        initial_longing=mean(p.wish["F"] for p in adults),
        unlinked=sum(
            not (p.mother or p.father) and w.time - p.born < 18 for p in w.people.values()
        ),
    )
    rows = []
    for year in range(0, HORIZON, BLOCK):
        stock = len(w.people)
        total = kids = older = adults_at_risk = coupled = childless = born = first = dead = 0
        for _ in range(BLOCK * TICKS):
            total += len(w.people)
            for p in w.people.values():
                age = w.time - p.born
                if age < 18:
                    kids += 1
                elif age < 50:
                    adults_at_risk += 1
                    coupled += bool(p.partner)
                    childless += p.female and not p.parity
                elif age >= 65:
                    older += 1
            next_id = w.next_id
            w.tick()
            born += w.events["born"]
            first += w.events["first"]
            dead += w.events["deaths"]
            for pid in range(next_id, w.next_id):
                depth[pid] = 1 + depth[w.people[pid].mother]
        if len(w.people) != stock + born - dead:
            raise ValueError("population ledger failed")
        rows.append(
            dict(
                seed=seed,
                case=case,
                elapsed=year + BLOCK,
                **initial,
                opening=stock,
                population=len(w.people),
                remaining=w.burn.remaining,
                exit_tick=w.burn.study_tick,
                depth=median(depth[i] for i in w.people) if w.people else None,
                births=born,
                first=first,
                deaths=dead,
                person_ticks=total,
                childless_ticks=childless,
                adult_ticks=adults_at_risk,
                partner_ticks=coupled,
                minor_ticks=kids,
                older_ticks=older,
            )
        )
    return rows


def contrast(a: float, b: float, relative: bool) -> float | None:
    # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
    if not relative:
        return a - b
    return 200 * (a - b) / (a + b) if a + b else None


def measure(values: list[float | None], margin: float) -> Row:
    # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
    sample = [v for v in values if v is not None and isfinite(v)]
    if len(sample) < 2 or len(sample) != len(values):
        return dict(delta=None, two_se=None, status="missing")
    delta = mean(sample)
    spread = 2 * stdev(sample) / sqrt(len(sample))
    status = "uncertain"
    if abs(delta) + spread <= margin:
        status = "pass"
    elif abs(delta) - spread > margin:
        status = "miss"
    return dict(delta=delta, two_se=spread, status=status)


def stable(passes: list[bool]) -> int | None:
    # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
    start = len(passes)
    while start and passes[start - 1]:
        start -= 1
    return start * BLOCK if len(passes) - start >= 2 else None


def simulate(path: Path, workers: int) -> None:
    # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
    path.parent.mkdir(exist_ok=True, parents=True)
    jobs = [(s, c) for s in SEEDS for c in CASES]
    with (
        path.open("x", encoding="utf-8", newline="") as stream,
        ProcessPoolExecutor(workers) as pool,
    ):
        for i, block in enumerate(pool.map(trial, jobs)):
            if not i:
                writer = csv.DictWriter(stream, fieldnames=list(block[0]))
                writer.writeheader()
            writer.writerows(block)
            stream.flush()
            if (i + 1) % 7 == 0:
                print(i + 1, "of", len(jobs), flush=True)


def main() -> None:
    # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    simulate(args.output, args.workers)


if __name__ == "__main__":
    main()
