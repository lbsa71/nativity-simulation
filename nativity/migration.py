"""Conditional Swedish gross flows with a constant sampling fraction."""

import csv
from functools import cache
from pathlib import Path
from random import Random

from .flow_people import Population

# @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
type Profile = list[tuple[int, bool, float]]
OPENING = 9482855
# @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
OPENINGS = {2012: OPENING, 2016: 9851017, 2020: 10327589}


@cache
def profiles() -> dict[tuple[int, str], Profile]:
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    result: dict[tuple[int, str], Profile] = {}
    with Path(__file__).with_name("migration.csv").open(encoding="utf-8") as stream:
        for r in csv.DictReader(stream):
            for key in ("immigrants", "emigrants"):
                result.setdefault((int(r["year"]), key), []).append(
                    (int(r["age"]), r["sex"] == "2", int(r[key]))
                )
    return result


def pooled(data: dict[tuple[int, str], Profile], key: str) -> Profile:
    # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
    weights: dict[tuple[int, bool], float] = {}
    for y in range(2012, 2016):
        for age, sex, n in data[y, key]:
            weights[age, sex] = weights.get((age, sex), 0.0) + n / 4
    return [(age, sex, n) for (age, sex), n in weights.items()]


def quota(total: float, fraction: float, ticks: int, step: int) -> int:
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    n = round(total * fraction)
    return round(n * (step + 1) / ticks) - round(n * step / ticks)


def sample(cells: Profile, n: int, offset: float) -> list[tuple[int, bool]]:
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    if not n:
        return []
    total = sum(cell[2] for cell in cells)
    result: list[tuple[int, bool]] = []
    upto = 0.0
    for age, female, count in cells:
        upto += count
        while len(result) < n and (len(result) + offset) * total < upto * n:
            result.append((age, female))
    if len(result) != n:
        raise ValueError("invalid migration weights")
    return result


def eligible(born: float, now: float, dt: float) -> bool:
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    return born <= now - dt + 1e-9


def apply(w: Population) -> None:
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    elapsed, step = divmod(w.index - 1, w.cfg.ticks)
    year = w.cfg.start + elapsed
    rng = Random(f"{w.cfg.seed}/migration/{w.index}")
    for key in ("emigrants", "immigrants"):
        # @spec SPEC-050#REQ-002 @adr ADR-024#DEC-002
        cells = (
            pooled(profiles(), key)
            if w.cfg.migration == "pooled" and year >= 2016
            else profiles()[year, key]
        )
        # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
        n = quota(
            sum(x[2] for x in cells), w.cfg.population / OPENINGS[w.cfg.start], w.cfg.ticks, step
        )
        group = sample(cells, n, rng.random())
        rng.shuffle(group)
        if key == "immigrants":
            for age, female in group:
                born = year - age + rng.random() * min(1, w.time - year + age)
                person = w.create(born)
                person.female = female
                w.event(person, key)
            continue
        pools: dict[tuple[bool, int], list[int]] = {}
        for p in w.people.values():
            if not eligible(p.born, w.time, w.dt):
                continue
            pools.setdefault((p.female, year - p.cohort), []).append(p.id)
        for age, female in group:
            if not pools:
                raise ValueError("insufficient residents for gross exits")
            cell = min(pools, key=lambda x: (x[0] != female, abs(x[1] - age)))
            pool = pools[cell]
            i = rng.randrange(len(pool))
            p = w.people[pool[i]]
            pool[i] = pool[-1]
            pool.pop()
            if not pool:
                del pools[cell]
            if cell != (female, age):
                w.events["migration_fallback"] += 1
            w.event(p, key, partner=p.partner)
            if p.pregnancy:
                w.event(p, "pregnancy_exit", route=p.pregnancy.route)
            w.disconnect(p)
            del w.people[p.id]
