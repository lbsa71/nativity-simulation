"""Repeat Swedish first-birth controls, varying responses to unsuccessful attempts."""

import argparse
import csv
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from functools import partial
from pathlib import Path

from .age_panel import SEEDS, Row
from .fecundity_panel import SETTINGS, Job
from .flow_people import Population
from .maternal_panel import simulate
from .progression import Tracker

# @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
ARMS = {
    "control": ("control", 0.0, 1.0),
    "pair": ("pair", 0.0, 1.0),
    "pause": ("pair", 0.5, 1.0),
    "strain": ("pair", 0.0, 2.0),
    "both": ("pair", 0.5, 2.0),
    "support": ("pair", 0.0, 0.5),
    "matched": ("matched", 0.0, 1.0),
    "matched_both": ("matched", 0.5, 2.0),
}
RULES = tuple(ARMS)
EVENTS = ("wait_review", "wait_pause", "wait_restart", "wait_exposed", "wait_split")


def design() -> list[Job]:
    # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
    return [
        (seed, arm, mode, rule)
        for seed in SEEDS
        for rule in RULES
        for arm, mode in (
            ("reference", "live"),
            ("reference", "free"),
            ("restart_reference", "free"),
        )
    ]


def run(job: Job, bank: Path) -> tuple[list[Row], ...]:
    # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
    seed, arm, mode, rule = job
    profile, pause, split = ARMS[rule]
    trace = Tracker()
    counts = [Counter[str]() for _ in range(4)]

    def observe(w: Population) -> None:
        # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
        if w.index == 0:
            w.cfg.fecundability = SETTINGS[profile] or None
            if rule != "control":
                w.cfg.waiting_response = {"pause": pause, "split": split}
        else:
            for e in w.log:
                kind = str(e["event"])
                if kind in EVENTS:
                    counts[min(3, int(str(e["parity"])))][kind] += 1
        if mode == "live":
            trace.observe(w)

    _, _, years, cells = simulate((seed, arm, mode, "weighted"), bank, observer=observe)
    follow = [r for r in trace.summarize() if r["group"] == "birth" and r["label"] == "all"]
    activity: list[Row] = [dict(prior=i, **{k: c[k] for k in EVENTS}) for i, c in enumerate(counts)]
    for row in years + cells + follow + activity:
        row.update(seed=seed, arm=arm, mode=mode, rule=rule)
    return years, cells, follow, activity


def main() -> None:
    # @spec SPEC-068#REQ-002 @adr ADR-042#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    jobs = design()
    with ExitStack() as stack, ProcessPoolExecutor(args.workers) as pool:
        files = [
            stack.enter_context((args.folder / f"{name}68.csv").open("x", newline=""))
            for name in ("panel", "cohorts", "follow", "activity")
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
            if i % 24 == 0:
                for f in files:
                    f.flush()
                print(i, "of", len(jobs), flush=True)


if __name__ == "__main__":
    main()
