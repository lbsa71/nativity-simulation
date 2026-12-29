"""Forward scenarios with a frozen Swedish start and no 2024 inputs."""

import argparse
import csv
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import median

from .flow_events import World
from .flow_people import Config


def trial(
    job: tuple[int, int, int, str], *, config: Config | None = None, last_year: bool = False
) -> dict[str, float | str]:
    # @spec SPEC-046#REQ-002 @adr ADR-020#DEC-002
    n, years, seed, case = job
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    cfg = config or Config(
        population=n,
        years=years,
        ticks=4,
        clock="continuous",
        seed=seed,
        opening="SE2024",
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        ancestry=False,
        family={},
        stopping={} if case == "choice" else None,
    )
    w = World(cfg)
    w.record = True
    residents = w.people.values()
    opening = dict(
        women=sum(p.female for p in residents),
        married=sum(p.married for p in residents),
        cohab=sum(bool(p.partner) and not p.married for p in residents),
        minors=sum(w.time - p.born < 18 for p in residents),
        unlinked=sum(w.time - p.born < 18 and not (p.mother or p.father) for p in residents),
        pending=sum(bool(p.pregnancy) for p in residents),
        trying=sum(p.female and p.trying for p in residents),
    )
    counts: Counter[str] = Counter()
    last: dict[int, float] = {}
    gaps: list[float] = []
    stock = n
    for step in range(years * cfg.ticks):
        # @spec SPEC-048#REQ-002 @adr ADR-022#DEC-002
        if last_year and step == (years - 1) * cfg.ticks:
            stock = len(residents)
            counts.clear()
            last.clear()
            gaps.clear()
        w.tick()
        counts.update(w.events)
        for e in w.log:
            if e["event"] != "deliveries":
                continue
            # @spec SPEC-047#REQ-002 @adr ADR-021#DEC-002
            pid = int(str(e["person"]))
            at = float(str(e["at"]))
            if pid in last:
                gaps.append(at - last[pid])
            last[pid] = at
            age = cfg.start + (w.index - 1) // cfg.ticks - w.people[pid].cohort
            group = max(15, min(45, age // 5 * 5))
            for i in range(int(str(e["children"]))):
                counts[f"age{group}"] += 1
                counts[f"order{min(3, 1 + int(str(e['prior'])) + i)}"] += 1
        if stock + counts["born"] + counts["immigrants"] - counts["deaths"] - counts[
            "emigrants"
        ] != len(residents):
            raise ValueError("unbalanced stock")
    if sum(counts[f"order{k}"] for k in (1, 2, 3)) != counts["born"]:
        raise ValueError("unbalanced births")
    keys = (
        "born",
        "deaths",
        "immigrants",
        "emigrants",
        "opening_born",
        "planned_born",
        "default_born",
        "order1",
        "order2",
        "order3",
        "plan_stop",
        "plan_pause",
        "plan_resume",
        *(f"age{k}" for k in range(15, 50, 5)),
    )
    return dict(
        n=n,
        years=years,
        seed=seed,
        case=case,
        **opening,
        end=len(residents),
        intervals=len(gaps),
        median_months=median(gaps) * 12 if gaps else "",
        **{k: counts[k] for k in keys},
    )


def main() -> None:
    # @spec SPEC-047#REQ-002 @adr ADR-021#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    jobs = [
        (n, years, seed, case)
        for n, years in [(10000, 1), (1500, 20)]
        for seed in range(71, 79)
        for case in ("base", "choice")
    ]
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
