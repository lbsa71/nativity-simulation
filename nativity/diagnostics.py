"""Synthetic counterfactuals for growth and the simulation clock."""

import argparse
import csv
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import ceil
from pathlib import Path
from typing import cast

from .flow_events import World
from .flow_people import Config, Person


def birth_clock(waits: list[float], ticks: int) -> list[float]:
    """Identical conception waits for one fixed couple. Zero selects continuous time."""
    # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
    ready = 0.0
    deliveries = []
    for wait in waits:
        due = ready + wait + 0.75
        birth = ceil(due * ticks - 1e-10) / ticks if ticks else due
        deliveries.append(birth)
        ready = birth + 0.5
    return deliveries


def rounded_tick(due: int, ticks: int) -> int:
    # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
    return ((due - 1) // ticks + 1) * ticks


class Probe(World):
    def __init__(self, cfg: Config, annual_outcome: bool, stop_two: bool):
        # @spec SPEC-044#REQ-001 @adr ADR-018#DEC-003
        super().__init__(cfg)
        self.record = True
        self.stop_two = stop_two
        self.annual_outcome = annual_outcome
        self.slack = 0.0
        self.pregnancies = 0

    def conceive(self, p: Person, q: Person | None, route: str, offset: float) -> None:
        # @spec SPEC-044#REQ-001 @adr ADR-018#DEC-003
        if self.stop_two and p.parity >= 2:
            return
        # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
        super().conceive(p, q, route, offset)
        pregnancy = p.pregnancy
        assert pregnancy is not None
        if self.annual_outcome:
            pregnancy.due = rounded_tick(pregnancy.due, self.cfg.ticks)
        duration = 0.75 if pregnancy.result == "live" else 0.25
        # @spec SPEC-045#REQ-002 @adr ADR-019#DEC-002
        if pregnancy.end_at is not None and self.annual_outcome:
            pregnancy.end_at = self.cfg.start + pregnancy.due / self.cfg.ticks
        if pregnancy.end_at is None or self.annual_outcome:
            self.slack += (pregnancy.due - self.index + 1) * self.dt - offset - duration
        self.pregnancies += 1


def diagnose(cfg: Config, annual_outcome: bool = False, stop_two: bool = False) -> dict[str, float]:
    # @spec SPEC-044#REQ-001 @adr ADR-018#DEC-003
    w = Probe(cfg, annual_outcome, stop_two)
    counts: Counter[str] = Counter()
    generation = dict.fromkeys(w.people, 0)
    children: Counter[int] = Counter()
    exposure = 0
    for _ in range(cfg.years * cfg.ticks):
        exposure += sum(p.female and 18 <= w.time - p.born < 50 for p in w.people.values())
        w.tick()
        counts.update(w.events)
        for e in w.log:
            pid = cast(int, e["person"])
            if e["event"] == "immigrants":
                generation[pid] = 0
            elif e["event"] == "born":
                mother = cast(int, e["mother"])
                children[mother] += 1
                generation[pid] = generation[mother] + 1
                counts["gen" + str(min(generation[pid], 3))] += 1
                counts["start_births"] += mother <= cfg.population
                counts["second"] += children[mother] == 2
                counts["higher"] += children[mother] > 2
        if (
            len(w.people)
            != cfg.population
            + counts["born"]
            + counts["immigrants"]
            - counts["deaths"]
            - counts["emigrants"]
        ):
            raise ValueError("unbalanced population")
    if counts["first"] + counts["second"] + counts["higher"] != counts["born"]:
        raise ValueError("unbalanced parity")
    keys = (
        "born",
        "deaths",
        "immigrants",
        "emigrants",
        "first",
        "second",
        "higher",
        "gen1",
        "gen2",
        "gen3",
        "start_births",
        "attempts",
        "matches",
        "separations",
        "loss",
        "termination",
        "twins",
    )
    return dict(
        end=len(w.people),
        woman_years=exposure * w.dt,
        # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
        extra_months=12 * w.slack / max(w.pregnancies, 1),
        **{k: counts[k] for k in keys},
    )


def trial(job: tuple[int, int, str, int, int, str]) -> dict[str, str | float]:
    # @spec SPEC-044#REQ-001 @adr ADR-018#DEC-003
    seed, ticks, case, n, years, clock = job
    closed = case in {"closed", "spread", "stop_two"}
    cfg = Config(
        population=n,
        clock=clock,
        years=years,
        ticks=ticks,
        seed=seed,
        family={},
        cohorts={2024 - i: 1.0 for i in range(80)}
        if case == "spread"
        else {1992: 1, 1996: 2, 2000: 1},
        rates={"immigrate": 0, "emigrate": 0} if closed else {},
    )
    # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
    results = diagnose(cfg, annual_outcome=case == "round", stop_two=case == "stop_two")
    return dict(
        seed=seed, ticks=ticks, case=case, population=n, years=years, clock=clock, **results
    )


def main() -> None:
    # @spec SPEC-044#REQ-002 @adr ADR-018#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--clock", choices=["step", "continuous"], default="step")
    parser.add_argument("--seeds", type=int, default=6)
    parser.add_argument("--population", type=int, default=160)
    parser.add_argument("--years", type=int, default=90)
    args = parser.parse_args()
    cases = [
        (1, "base"),
        (4, "base"),
        (12, "base"),
        (4, "round"),
        (12, "round"),
        (4, "closed"),
        (4, "spread"),
        (4, "stop_two"),
    ]
    jobs = [
        (seed, ticks, case, args.population, args.years, args.clock)
        for seed in range(71, 71 + args.seeds)
        for ticks, case in cases
    ]
    args.output.parent.mkdir(exist_ok=True, parents=True)
    with (
        args.output.open("x", encoding="utf-8", newline="") as stream,
        ProcessPoolExecutor(args.workers) as pool,
    ):
        for i, row in enumerate(pool.map(trial, jobs)):
            if not i:
                writer = csv.DictWriter(stream, fieldnames=list(row))
                writer.writeheader()
            writer.writerow(row)
            stream.flush()


if __name__ == "__main__":
    main()
