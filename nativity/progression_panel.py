"""Run locked Swedish sibling comparisons under five opening policies."""

import argparse
import csv
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from functools import cache, partial
from math import exp, log1p
from pathlib import Path
from random import Random
from zipfile import ZipFile

from .age_panel import SEEDS, Row
from .flow_people import Person, Population
from .maternal_panel import simulate
from .progression import Tracker, residents
from .sweden import pending

# @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
RULES = ("control", "no_try", "no_preg", "neither", "conditional")
type Job = tuple[int, str, str, str]
FILES = ("panel65", "cohorts65", "stock65", "follow65")


def design() -> list[Job]:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    return [
        (s, a, m, r)
        for s in SEEDS
        for r in RULES
        for a, m in (("reference", "live"), ("reference", "free"), ("restart_reference", "free"))
    ]


def prior_rate(start: int, series: dict[int, tuple[float, float]]) -> float:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    pairs = [series[y] for y in range(start - 3, start)]
    denominator = sum(e for _, e in pairs)
    return sum(rate * e for rate, e in pairs) / denominator if denominator else 0.0


@cache
def rates(archive: Path, start: int) -> dict[tuple[int, int], float]:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    def rows(name: str) -> dict[tuple[int, int], list[str]]:
        # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
        with ZipFile(archive) as z:
            lines = z.read(name).decode("utf-8-sig").splitlines()[3:]
        return {
            (int(v[0]), int(v[1])): v
            for line in lines
            if (v := line.split()) and v[1].isdigit() and start - 3 <= int(v[0]) < start
        }

    mic = rows("SWEmic.txt")
    exposure = rows("SWEexposRRpac.txt")
    result = {}
    for age in range(18, 50):
        for k in (1, 2):
            samples = {}
            for y in range(start - 3, start):
                e = float(exposure[y, age][k + 2])
                samples[y] = (float(mic[y, age][k + 2]) if e else 0.0, e)
            result[age, k] = prior_rate(start, samples)
    return result


def switches(rule: str) -> tuple[bool, bool]:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    if rule not in RULES:
        raise ValueError("Unknown intervention")
    return rule in ("no_try", "neither", "conditional"), rule in (
        "no_preg",
        "neither",
        "conditional",
    )


def change_opening(w: Population, rule: str, archive: Path) -> None:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    drop_try, drop_preg = switches(rule)
    women = residents(w)
    for p in women:
        if drop_try and p.trying:
            for a in (p, w.people[p.partner]):
                a.intention = a.trying = False
                a.protected = True
                if rule == "conditional":
                    a.reviewed = -1
        if drop_preg:
            p.pregnancy = None
    if rule != "conditional":
        return
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    prior = rates(archive, w.cfg.start)
    rng = Random(f"opening-pregnancy/{w.cfg.start}/{w.cfg.seed}")
    r = w.cfg.rates
    live = (1 - r["loss"] - r["termination"]) * (1 + r["twins"])
    demand: dict[tuple[int, int], float] = defaultdict(float)
    eligible: dict[tuple[int, int], list[Person]] = defaultdict(list)
    for p in women:
        age = int(w.time - p.born)
        cell = age, p.parity
        rate = prior[cell]
        pending(w, p, rate, rng)
        probability = r["conceive"] * exp(-(((age - 27) / 13) ** 2))
        demand[cell] += rate / live / (-log1p(-probability))
        if p.partner and not p.pregnancy and p.last_birth + 0.5 <= w.time:
            eligible[cell].append(p)
    rng = Random(f"opening-attempt/{w.cfg.start}/{w.cfg.seed}")
    for cell, group in eligible.items():
        for p in group:
            if rng.random() < min(1.0, demand[cell] / len(group)):
                for a in (p, w.people[p.partner]):
                    a.trying = a.intention = True
                    a.protected = False
                    a.reviewed = a.parity


def run(job: Job, bank: Path, archive: Path) -> tuple[list[Row], ...]:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    seed, arm, mode, rule = job
    trace = Tracker()
    stock: list[Row] = []

    def observe(w: Population) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        if w.index == 0:
            change_opening(w, rule, archive)
            women = residents(w)
            for k in (1, 2):
                group = [p for p in women if p.parity == k]
                if any(p.trying and (p.pregnancy or not p.partner) for p in group):
                    raise ValueError("Conflicting opening states")
                stock.append(
                    dict(
                        prior=k,
                        n=len(group),
                        trying=sum(p.trying for p in group),
                        pregnant=sum(bool(p.pregnancy) for p in group),
                        live=sum(bool(p.pregnancy and p.pregnancy.result == "live") for p in group),
                    )
                )
        if mode == "live":
            trace.observe(w)

    _, _, years, cells = simulate((seed, arm, mode, "weighted"), bank, observer=observe)
    follow = trace.summarize()
    for row in years + cells + stock + follow:
        row.update(seed=seed, arm=arm, mode=mode, rule=rule)
    return years, cells, stock, follow


def main() -> None:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("archive", type=Path)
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
        for i, result in enumerate(
            pool.map(partial(run, bank=args.bank, archive=args.archive), jobs), 1
        ):
            if i == 1:
                writers = [
                    csv.DictWriter(f, fieldnames=list(rows[0]))
                    for f, rows in zip(files, result, strict=True)
                ]
                for writer in writers:
                    writer.writeheader()
            for writer, rows in zip(writers, result, strict=True):
                writer.writerows(rows)
            if i % 15 == 0:
                for f in files:
                    f.flush()
                print(i, "of", len(jobs), flush=True)


if __name__ == "__main__":
    main()
