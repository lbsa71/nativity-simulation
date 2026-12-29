"""Measure time since the first attempt separately from time since delivery."""

import argparse
import csv
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from pathlib import Path

from .age_panel import SEEDS, Row
from .flow_people import Population
from .maternal_panel import simulate
from .parity_report import read
from .progression import EXITS, STARTS, Spell, Tracker


def clocks(s: Spell) -> Counter[str]:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    events = s.history
    attempts = [t for k, t in events if k in STARTS]
    conceptions = [t for k, t in events if k.endswith("_conceptions")]
    birth = next((t for k, t in events if k == "deliveries"), float("inf"))
    departed = next((t for k, t in events if k in EXITS), float("inf"))
    first = conceptions[0] if conceptions else float("inf")
    attempt = attempts[0] if attempts else float("inf")
    cutoff = s.at + 3
    c: Counter[str] = Counter(n=1)
    if min(first, attempt) > cutoff:
        c["exited" if departed <= cutoff else "waiting"] = 1
    elif first < attempt:
        c["pregnancy_first"] = 1
    else:
        c["started"] = 1
        c["preg12"] = int(first <= attempt + 1)
        c["preg24"] = int(first <= attempt + 2)
        c["birth36"] = int(birth <= attempt + 3)
        c["exit36"] = int(departed <= attempt + 3)
        if first <= attempt + 2:
            outcome = next(
                (
                    k
                    for k, t in events
                    if first <= t <= first + 1
                    and k in {"loss", "termination", "deliveries"} | EXITS
                ),
                None,
            )
            if not outcome:
                raise ValueError("Missing pregnancy outcome")
            c["first_" + ("exit" if outcome in EXITS else outcome)] = 1
    return c


def replay(seed: int, bank: Path) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    t = Tracker()
    status = {}

    def observe(w: Population) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        t.observe(w)
        for pid, s in t.current.items():
            if s.state != "birth" or not 0 <= s.at + 3 - w.time < w.dt:
                continue
            p = w.people[pid]
            q = w.people.get(p.partner)
            if not q:
                reason = "single"
            elif p.plan != "open" or q.plan != "open":
                reason = "paused_or_stopped"
            else:
                reason = "both_open"
            status[id(s)] = reason

    _, _, years, _ = simulate((seed, "reference", "live", "weighted"), bank, observer=observe)
    totals: dict[int, Counter[str]] = {1: Counter(), 2: Counter()}
    for s in t.all:
        if s.state != "birth" or not 2012 <= s.at < 2017:
            continue
        row = clocks(s)
        if row["waiting"]:
            row[status[id(s)]] = 1
        totals[s.prior].update(row)
    return years, [dict(prior=k, **v) for k, v in totals.items()]


def main() -> None:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    control = {
        (int(r["seed"]), int(r["year"])): r
        for r in read(args.folder / "panel65.csv")
        if r["mode"] == "live" and r["rule"] == "control"
    }
    totals: dict[int, Counter[str]] = {1: Counter(), 2: Counter()}
    with ProcessPoolExecutor(args.workers) as pool:
        for years, rows in pool.map(partial(replay, bank=args.bank), SEEDS):
            for r in years:
                frozen = control[r["seed"], r["year"]]
                if any(str(v) != frozen[k] for k, v in r.items() if k != "rule"):
                    raise ValueError("Live replay differs")
            for row in rows:
                totals[row.pop("prior")].update(row)
    fields = [
        "n",
        "started",
        "pregnancy_first",
        "exited",
        "waiting",
        "single",
        "paused_or_stopped",
        "both_open",
        "preg12",
        "preg24",
        "first_deliveries",
        "first_loss",
        "first_termination",
        "first_exit",
        "birth36",
        "exit36",
    ]
    with (args.folder / "clocks65.csv").open("x", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["prior", *fields])
        for prior, c in totals.items():
            if (
                sum(c[k] for k in fields[1:5]) != c["n"]
                or sum(c[k] for k in fields[5:8]) != c["waiting"]
                or sum(c[k] for k in fields[10:14]) != c["preg24"]
            ):
                raise ValueError("Incomplete follow-up")
            writer.writerow([prior, *(c[k] for k in fields)])


if __name__ == "__main__":
    main()
