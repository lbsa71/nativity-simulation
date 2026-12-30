"""Retrieve baseline parents by seed before any intervention or pregnancy outcome."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

from .age_panel import SEEDS, Row
from .flow_people import Population
from .maternal_panel import simulate
from .parity_report import read


def collect(seed: int, bank: Path) -> tuple[list[Row], list[int]]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    parents: list[int] = []

    def snapshot(w: Population) -> None:
        # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
        if w.index == 0:
            parents.extend(p.id for p in w.people.values() if p.parity)

    _, _, years, _ = simulate((seed, "reference", "free", "weighted"), bank, observer=snapshot)
    return years, parents


def main() -> None:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    control = {
        (int(r["seed"]), int(r["year"])): r
        for r in read(args.folder / "panel67.csv")
        if r["mode"] == "free" and r["arm"] == "reference" and r["rule"] == "control"
    }
    with (
        ProcessPoolExecutor(args.workers) as pool,
        (args.folder / "parents67.csv").open("x", newline="") as stream,
    ):
        writer = csv.writer(stream)
        writer.writerow(["seed", "person"])
        for s, (years, parents) in zip(
            SEEDS, pool.map(partial(collect, bank=args.bank), SEEDS), strict=True
        ):
            for r in years:
                if any(str(v) != control[s, r["year"]][k] for k, v in r.items() if k != "rule"):
                    raise ValueError("Opening control mismatch")
            writer.writerows((s, pid) for pid in parents)


if __name__ == "__main__":
    main()
