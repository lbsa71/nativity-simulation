"""Replay identical Swedish scenarios after reconstructing the opening histories."""

import argparse
import csv
from collections import Counter
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from functools import lru_cache, partial
from pathlib import Path
from random import Random

from .age_panel import SEEDS, SIZE, Row
from .first_lock import LiveWorld, TracedWorld, targets
from .first_panel import ARMS, run
from .flow_people import Config, Population
from .maternal_hfd import load
from .maternal_opening import assign, distribution, relink
from .migration import OPENINGS
from .sweden import seed as seed_sweden

# @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
type Job = tuple[int, str, str, str]
cached = lru_cache(maxsize=3)(load)
FILES = ("open64", "audit64", "panel64", "cohorts64")


def design() -> list[Job]:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    return [(s, arm, "free", "weighted") for s in SEEDS for arm in ARMS] + [
        (s, "reference", mode, rule)
        for s in SEEDS
        for mode, rule in (("live", "weighted"), ("free", "uniform"))
    ]


def simulate(
    job: Job, folder: Path, *, observer: Callable[[Population], None] | None = None
) -> tuple[list[Row], ...]:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    seed, arm, mode, rule = job
    start = ARMS[arm][0]
    opening: list[Row] = []
    audit: list[Row] = []

    def rebuild(w: Population) -> None:
        # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
        stock, bank = cached(folder, start, rule == "weighted")
        people = list(w.people.values())
        before = distribution(w)
        old = sum(w.time - p.born < 18 and not (p.mother or p.father) for p in people)
        histories, missing = assign(people, start, stock, bank, Random(f"assign/{start}/{seed}"))
        stats = relink(w, histories, Random(f"links/{start}/{seed}"))
        links: Counter[int] = Counter()
        for p in people:
            if p.mother in histories:
                links[p.mother] += 1
                if p.cohort not in histories[p.mother] or p.born > w.people[p.mother].last_birth:
                    raise ValueError("Child outside mother's history")
        if len(people) != SIZE or any(len(h) < links[i] for i, h in histories.items()):
            raise ValueError("Opening stock mismatch")
        if arm in ("reference", "restart_reference") and mode == "free":
            meta: Row = dict(seed=seed, start=start, rule=rule)
            audit.append(
                dict(
                    **meta,
                    missing=missing,
                    old_unlinked=old,
                    slots=stats["slots"],
                    matched=stats["matched"],
                    unlinked=stats["unlinked"],
                )
            )
            for phase, d in (("before", before), ("after", distribution(w))):
                for (age, parity, duration), n in sorted(d.items()):
                    opening.append(
                        dict(**meta, phase=phase, age=age, parity=parity, duration=duration, n=n)
                    )

    class Rebuilt(TracedWorld):
        def seed_population(self) -> None:
            # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
            seed_sweden(self, rebuild)

        def tick(self) -> None:
            # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
            super().tick()
            if observer:
                observer(self)

    class RebuiltLive(LiveWorld):
        def seed_population(self) -> None:
            # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
            seed_sweden(self, rebuild)

        def tick(self) -> None:
            # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
            super().tick()
            if observer:
                observer(self)

    def create(cfg: Config) -> TracedWorld:
        # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
        if cfg.ancestry:
            raise ValueError("Requires unlinked Swedish opening")
        # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
        world = (
            RebuiltLive(cfg, targets(), SIZE / OPENINGS[start]) if mode == "live" else Rebuilt(cfg)
        )

        if observer:
            observer(world)
        return world

    years, cells = run((seed, arm, mode), factory=create)
    for row in years + cells:
        row["rule"] = rule
    return opening, audit, years, cells


def main() -> None:
    # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    jobs = design()
    with ExitStack() as stack, ProcessPoolExecutor(args.workers) as pool:
        files = [
            stack.enter_context((args.folder / f"{name}.csv").open("x", newline=""))
            for name in FILES
        ]
        for i, result in enumerate(pool.map(partial(simulate, folder=args.bank), jobs), 1):
            if i == 1:
                writers = [
                    csv.DictWriter(f, fieldnames=list(rows[0]))
                    for f, rows in zip(files, result, strict=True)
                ]
                for writer in writers:
                    writer.writeheader()
            for writer, rows in zip(writers, result, strict=True):
                writer.writerows(rows)
            if i % 12 == 0:
                for f in files:
                    f.flush()
                print(i, "of", len(jobs), flush=True)


if __name__ == "__main__":
    main()
