"""Run fixed DPB controls, collecting annual counts and complete follow-up spells."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

from .age_panel import ROOT, SEEDS, Row, trial
from .parity_panel import select
from .spacing import KEYS, Spells

# @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
ARMS = {
    "reference": (2012, False, (6.0, 6.0, 6.0)),
    "common": (2012, False, (12.0, 12.0, 12.0)),
    "separate": (2012, False, (12.0, 24.0, 18.0)),
    "restart": (2020, False, (12.0, 24.0, 18.0)),
    "fit_reference": (2012, True, (6.0, 6.0, 6.0)),
    "fit_separate": (2012, True, (12.0, 24.0, 18.0)),
}


def simulate(job: tuple[int, str]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    seed, arm = job
    start, fitted, months = ARMS[arm]
    factors = select(ROOT / "docs/training61.csv") if fitted else None
    spells = Spells() if start == 2012 else None
    years = trial(
        (seed, "DPB"),
        start=start,
        factors=factors,
        track=True,
        waits=dict(zip(KEYS, months, strict=True)),
        spells=spells,
    )
    for row in years:
        row.update(arm=arm, start=start)
    cohorts: list[Row] = []
    if spells:
        for record in spells.summary():
            cohorts.append(dict(seed=seed, arm=arm, **record))
    return years, cohorts


def main() -> None:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.folder.mkdir(parents=True, exist_ok=True)
    with (
        ProcessPoolExecutor(args.workers) as pool,
        (args.folder / "spacing62.csv").open("x", newline="", encoding="utf-8") as annual,
        (args.folder / "gaps62.csv").open("x", newline="", encoding="utf-8") as gaps,
    ):
        for i, (years, cohorts) in enumerate(pool.map(simulate, product(SEEDS, ARMS)), 1):
            if i == 1:
                a = csv.DictWriter(annual, fieldnames=list(years[0]))
                c = csv.DictWriter(gaps, fieldnames=list(cohorts[0]))
                a.writeheader()
                c.writeheader()
            a.writerows(years)
            c.writerows(cohorts)
            if i % 12 == 0:
                annual.flush()
                gaps.flush()
                print(i, "runs", flush=True)


if __name__ == "__main__":
    main()
