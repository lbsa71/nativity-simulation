"""Collect first-birth cohort trajectories and simulate scaled external deliveries."""

import argparse
import csv
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

from .age_panel import ROOT, SEEDS, SIZE, YEARS, Row, trial
from .first_lock import LiveWorld, TracedWorld, targets
from .flow_people import Config
from .migration import OPENINGS
from .parity import ORDERS
from .parity_panel import select
from .spacing import KEYS
from .spacing_panel import ARMS as PREVIOUS

# @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
ARMS = PREVIOUS | {"restart_reference": (2020, False, (6.0, 6.0, 6.0))}
COLUMNS = [f"{k}_{y}" for y in YEARS for k in ORDERS[1:]]


def run(
    job: tuple[int, str, str], *, factory: Callable[[Config], TracedWorld] | None = None
) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    seed, arm, mode = job
    start, fitted, months = ARMS[arm]
    factors = select(ROOT / "docs/training61.csv") if fitted else None
    worlds: list[TracedWorld] = []

    def create(cfg: Config) -> TracedWorld:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        # @spec SPEC-064#REQ-002 @adr ADR-038#DEC-002
        w = (
            factory(cfg)
            if factory
            else (
                LiveWorld(cfg, targets(), SIZE / OPENINGS[start])
                if mode == "live"
                else TracedWorld(cfg)
            )
        )
        worlds.append(w)
        return w

    years = trial(
        (seed, "DPB"),
        start=start,
        factors=factors,
        track=True,
        waits=dict(zip(KEYS, months, strict=True)),
        world_factory=create,
    )
    w = worlds[0]
    h = w.histories
    for r in years:
        y = r["year"]
        r.update(start=start, arm=arm, mode=mode, fallback=0, unlinked=0)
        if isinstance(w, LiveWorld):
            r.update(fallback=w.fallback[y], unlinked=w.unlinked[y])
            if sum(w.requested[y, a] for a in range(14, 51)) != r["b1"]:
                raise ValueError("First delivery scheduling error")
            if any(
                w.actual[y, a] != (h.cells[y, a]["n"] if (y, a) in h.cells else 0)
                for a in range(14, 51)
            ):
                raise ValueError("Wrong maternal age in delivery")
        if sum(c["n"] for (yr, _), c in h.cells.items() if yr == y) != r["b1"]:
            raise ValueError("First births not reconciled")
        for k in ORDERS[1:]:
            key = f"{k}_{y}"
            if h.existing[key] + sum(c[key] for c in h.cells.values()) != r[k]:
                raise ValueError("Missing or repeated sibling")
            r["entry_" + k] = h.existing[key]
    cohorts: list[Row] = []
    for (year, age), c in sorted(h.cells.items()):
        row: Row = dict(seed=seed, arm=arm, mode=mode, year=year, age=age, n=c["n"])
        row.update({k: c[k] for k in COLUMNS})
        cohorts.append(row)
    return years, cohorts


def main() -> None:
    # @spec SPEC-063#REQ-002 @adr ADR-037#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    jobs = list(product(SEEDS, ARMS, ("free", "live")))
    with (
        ProcessPoolExecutor(args.workers) as pool,
        (args.folder / "first63.csv").open("x", newline="", encoding="utf-8") as annual,
        (args.folder / "cohorts63.csv").open("x", newline="", encoding="utf-8") as cohorts,
    ):
        for i, (years, cells) in enumerate(pool.map(run, jobs), 1):
            if i == 1:
                a = csv.DictWriter(annual, fieldnames=list(years[0]))
                c = csv.DictWriter(cohorts, fieldnames=list(cells[0]))
                a.writeheader()
                c.writeheader()
            a.writerows(years)
            c.writerows(cells)
            if i % 14 == 0:
                annual.flush()
                cohorts.flush()
                print(i, "of", len(jobs), flush=True)


if __name__ == "__main__":
    main()
