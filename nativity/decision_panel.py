"""Frozen opening and first births, separate readiness and waiting experiments."""

import argparse
import csv
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from functools import partial
from pathlib import Path

from .age_panel import SEEDS, Row
from .decision_history import Opportunity
from .flow_events import World
from .flow_people import Population
from .maternal_panel import simulate
from .progression import Spell, Tracker
from .progression_times import clocks

# @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
RULES = ("control", "low", "high", "slow", "fast", "low_second", "fast_second")
type Job = tuple[int, str, str, str]


def settings(rule: str) -> tuple[dict[int, float], list[float] | None]:
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    if rule not in RULES:
        raise ValueError("Unknown rule")
    orders = (1,) if rule.endswith("_second") else (1, 2)
    if rule == "control":
        return {}, None
    if rule.startswith("low") or rule == "high":
        return {k: 0.46 if rule == "high" else 0.26 for k in orders}, None
    multiplier = 2.0 if rule.startswith("fast") else 0.5
    return {}, [multiplier if k in orders else 1.0 for k in range(4)]


def design() -> list[Job]:
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    return [
        (s, a, m, r)
        for s in SEEDS
        for r in RULES
        for a, m in (("reference", "live"), ("reference", "free"), ("restart_reference", "free"))
    ]


def selected(s: Spell, decisions: list[Opportunity], partner: int) -> Row:
    # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
    times = dict.fromkeys(("plan", "age", "mother", "partner", "both", "waiting"), 0.0)
    same = True
    faster = low = partial = False
    for d in decisions:
        months = 12 * d.duration(s.at)
        if not months:
            continue
        same &= d.partner == partner
        reason = d.reason()
        times[reason] += months
        faster |= d.faster(s.at)
        low |= d.open_plans and not d.closed and min(d.a, d.b) >= 0.26
        partial |= d.open_plans and not d.closed and 0.26 <= min(d.a, d.b) < 0.36
        if reason == "waiting" and d.delay + 1e-8 < months / 12:
            raise ValueError("Missed attempt in selected history")
    outside = 30 - sum(times.values())
    if outside < -1e-6:
        raise ValueError("Overlapping opportunities")
    future = s.counts(96)
    return dict(
        prior=s.prior,
        **times,
        outside=max(0.0, outside),
        different=int(not same),
        faster=int(faster),
        low=int(low),
        added=int(partial),
        attempt8=future["attempt"],
        pregnant8=future["pregnant"],
        birth8=future["delivery"],
        exit8=future["exit"],
    )


def run(job: Job, bank: Path) -> tuple[list[Row], ...]:
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    seed, arm, mode, rule = job
    trace = Tracker()
    decisions: dict[int, list[Opportunity]] = defaultdict(list)
    status: dict[int, tuple[int, int]] = {}

    def observe(w: Population) -> None:
        # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
        if not isinstance(w, World):
            raise TypeError("Expected flow world")
        if w.index == 0:
            w.attempt_thresholds, w.cfg.parity_hazards = settings(rule)
            if rule == "control" and mode == "live":
                w.decision_trace = []
        if mode != "live":
            return
        trace.observe(w)
        # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
        if w.decision_trace is None:
            return
        for d in w.decision_trace:
            decisions[d.mother].append(d)
        w.decision_trace.clear()
        for pid, s in trace.current.items():
            if s.state != "birth" or not 0 <= s.at + 3 - w.time < w.dt:
                continue
            p = w.people[pid]
            q = w.people.get(p.partner)
            if q and p.plan == q.plan == "open":
                status[id(s)] = pid, q.id

    _, _, years, cells = simulate((seed, arm, mode, "weighted"), bank, observer=observe)
    follow = [r for r in trace.summarize() if r["group"] == "birth" and r["label"] == "all"]
    picked = []
    for s in trace.all:
        if id(s) in status and 2012 <= s.at < 2017 and clocks(s)["waiting"]:
            pid, partner = status[id(s)]
            picked.append(selected(s, decisions[pid], partner))
    for row in years + cells + follow + picked:
        row.update(seed=seed, arm=arm, mode=mode, rule=rule)
    return years, cells, follow, picked


def main() -> None:
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    jobs = design()
    names = ("panel66", "cohorts66", "follow66", "picked66")
    with ExitStack() as stack, ProcessPoolExecutor(args.workers) as pool:
        files = [
            stack.enter_context((args.folder / f"{name}.csv").open("x", newline=""))
            for name in names
        ]
        for i, result in enumerate(pool.map(partial(run, bank=args.bank), jobs), 1):
            if i == 1:
                writers = [
                    csv.DictWriter(f, fieldnames=list(rows[0]))
                    for f, rows in zip(files, result, strict=True)
                ]
                for writer in writers:
                    writer.writeheader()
            for writer, rows in zip(writers, result, strict=True):
                writer.writerows(rows)
            if i % 21 == 0:
                for f in files:
                    f.flush()
                print(i, "of", len(jobs), flush=True)


if __name__ == "__main__":
    main()
