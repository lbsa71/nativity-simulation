"""Paired Swedish age-mechanism experiment with dated gross migration."""

import argparse
import csv
import json
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
from typing import Any

from .flow_events import World
from .flow_graph import Signals
from .flow_people import Config
from .parity import ORDERS, bucket, source_order
from .spacing import Spells

# @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
type Row = dict[str, Any]
SEEDS = range(701, 725)
YEARS = range(2012, 2025)
SIZE = 5000
ROOT = Path(__file__).resolve().parents[1]


def scenarios() -> dict[str, Signals | None]:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    cases: dict[str, Signals | None] = {}
    for d, p, b in product((0, 1), repeat=3):
        name = "D" * d + "P" * p + "B" * b or "none"
        cases[name] = dict(timing=d, partner=p, biology=b)
    cases.update(
        legacy=None,
        frozen=dict(freeze=1),
        no_rush=dict(urgency=0),
        neutral=dict(retirement=0),
        positive=dict(retirement=1),
        later=dict(extra=2),
    )
    return cases


def trial(
    job: tuple[int, str],
    *,
    start: int = 2012,
    end: int = 2024,
    factors: list[float] | None = None,
    no_attempts: bool = False,
    track: bool = False,
    waits: Signals | None = None,
    spells: Spells | None = None,
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    world_factory: Callable[[Config], World] = World,
) -> list[Row]:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    seed, case = job
    raw = json.loads((ROOT / "examples/historik.json").read_text(encoding="utf-8"))
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    raw.update(
        seed=seed,
        years=end - start + 1,
        population=SIZE,
        age_model=scenarios()[case],
        start=start,
        opening=f"SE{start}",
        parity_hazards=factors,
        # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
        sibling_wait_months=waits,
        attempt_scale=0 if no_attempts else 1,
    )
    delivered: set[int] = set()
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    world = world_factory(Config(**raw))
    world.record = True
    born_at = {p.id: p.born for p in world.people.values()}
    rows = []
    for year in range(start, end + 1):
        opening = len(world.people)
        row: Row = dict(
            seed=seed,
            case=case,
            year=year,
            opening=opening,
            born=0,
            first=0,
            siblings=0,
            attempts=0,
            first_attempts=0,
            loss=0,
            termination=0,
            planned_conceptions=0,
            default_conceptions=0,
            deaths=0,
            immigrants=0,
            emigrants=0,
        )
        counts = list(row)[4:]
        # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
        if track:
            row.update(
                dict.fromkeys(
                    (*ORDERS, "opening_siblings", "simulated_siblings", "multiple_siblings"), 0
                )
            )
            exposure = [0] * 4
            starts = [0] * 4
        under = mid = older = fathers = firsts = 0
        mother_sum = father_sum = gap_sum = 0.0
        for _ in range(world.cfg.ticks):
            # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
            if track:
                for p in world.people.values():
                    if p.female and 18 <= world.time - p.born < 50:
                        exposure[bucket(p.parity)] += 1
            next_id = world.next_id
            world.tick()
            for i in range(next_id, world.next_id):
                born_at[i] = world.people[i].born
            for key in counts:
                row[key] += world.events[key]
            for event in world.log:
                # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
                if spells is not None and event["event"] in ("deliveries", "attempts"):
                    pid = int(str(event["person"]))
                    at = float(str(event["at"]))
                    if event["event"] == "deliveries":
                        spells.birth(pid, int(str(event["prior"])), int(str(event["children"])), at)
                    else:
                        spells.attempt(pid, at)
                # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
                if track and event["event"] == "attempts":
                    starts[bucket(int(str(event["parity"])))] += 1
                if track and event["event"] == "deliveries":
                    pid = int(str(event["person"]))
                    for i, origin in source_order(
                        int(str(event["prior"])), int(str(event["children"])), pid in delivered
                    ):
                        row[ORDERS[i]] += 1
                        if i:
                            row[origin + "_siblings"] += 1
                    delivered.add(pid)
                if event["event"] == "deliveries" and event["prior"] == 0:
                    firsts += 1
                    mother_sum += float(str(event["at"])) - born_at[int(str(event["person"]))]
                if event["event"] != "born":
                    continue
                mother = int(str(event["mother"]))
                age = year - int(born_at[mother])
                under += age < 30
                mid += 30 <= age < 35
                older += age >= 35
                father = int(str(event["father"]))
                if father and father in born_at:
                    fathers += 1
                    father_sum += float(str(event["at"])) - born_at[father]
                    gap_sum += born_at[mother] - born_at[father]
        row.update(
            under30=under,
            age30_34=mid,
            age35plus=older,
            first_age_sum=mother_sum,
            fathers=fathers,
            father_age_sum=father_sum,
            gap_sum=gap_sum,
            closing=len(world.people),
        )
        if (
            row["born"] != under + mid + older
            or row["born"] != row["first"] + row["siblings"]
            or firsts != row["first"]
            or row["closing"]
            != opening + row["born"] - row["deaths"] + row["immigrants"] - row["emigrants"]
        ):
            raise ValueError("Birth or population balance mismatch")
        # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
        if track:
            if (
                row["b1"] != firsts
                or sum(row[k] for k in ORDERS) != row["born"]
                or row["siblings"]
                != sum(row[k + "_siblings"] for k in ("opening", "simulated", "multiple"))
                or sum(starts) != row["attempts"]
            ):
                raise ValueError("Birth-order ledger mismatch")
            for i in range(4):
                row[f"women{i}"] = exposure[i] / world.cfg.ticks
                row[f"starts{i}"] = starts[i]
        rows.append(row)
    return rows


def main() -> None:
    # @spec SPEC-059#REQ-002 @adr ADR-033#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    args.output.parent.mkdir(exist_ok=True, parents=True)
    jobs = list(product(SEEDS, scenarios()))
    with (
        args.output.open("x", encoding="utf-8", newline="") as stream,
        ProcessPoolExecutor(args.workers) as pool,
    ):
        for i, rows in enumerate(pool.map(trial, jobs), 1):
            if i == 1:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
            writer.writerows(rows)
            if i % len(scenarios()) == 0:
                stream.flush()
                print(i, "of", len(jobs), flush=True)


if __name__ == "__main__":
    main()
