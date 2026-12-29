"""Link adult cohorts to existing child counts without creating residents."""

import csv
from collections import defaultdict
from functools import cache
from pathlib import Path
from random import Random
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .flow_people import Person, Population

# @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
type Mortality = dict[tuple[bool, int, int], float]
type Mothers = dict[int, dict[int, int]]


@cache
def tables() -> tuple[Mortality, Mothers]:
    # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
    q: Mortality = {}
    births: Mothers = defaultdict(dict)
    with Path(__file__).with_name("parents.csv").open(encoding="utf-8") as stream:
        for year, age, sex, rate, n in list(csv.reader(stream))[1:]:
            if rate:
                q[sex == "2", int(age), int(year)] = float(rate) / 1000
            if n and 16 <= int(age) < 49:
                births[int(year)][int(age)] = int(n)
    return q, births


def survival(q: Mortality, female: bool, age: int, born: int, start: int) -> float | None:
    # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
    prob = 1.0
    for year in range(born, start):
        risk = q.get((female, age + year - born, max(1960, year)))
        if risk is None:
            return None
        prob *= 1 - risk
    return prob


def close_kin(a: int, ancestors: set[int], b: int, others: set[int]) -> bool:
    # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
    return a in others or b in ancestors or not ancestors.isdisjoint(others)


def link(w: "Population") -> None:
    # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
    rng = Random(f"{w.cfg.seed}/ancestors")
    q, births = tables()
    dates: dict[int, list[float]] = defaultdict(list)
    pools: dict[tuple[bool, int], list[int]] = defaultdict(list)
    for p in w.people.values():
        for pid in (p.mother, p.father):
            if pid:
                dates[pid].append(p.born)
    for p in w.people.values():
        if p.parity > len(dates[p.id]):
            pools[p.female, p.cohort].append(p.id)
    for group in pools.values():
        rng.shuffle(group)

    def valid(parent: "Person", child: "Person", other: int, target: int) -> bool:
        # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
        gap = child.born - parent.born
        if not 16 <= gap < (49 if parent.female else 65) or abs(gap - target) > 6:
            return False
        if parent.parity <= len(dates[parent.id]) or any(
            abs(child.born - d) < 1.25 for d in dates[parent.id]
        ):
            return False
        if other and w.related(parent, w.people[other]):
            return False
        if child.partner and w.related(parent, w.people[child.partner]):
            return False
        return True

    def choose(child: "Person", female: bool, target: int, other: int) -> int:
        # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
        preferred = w.people[other].partner if other else 0
        if preferred and valid(w.people[preferred], child, other, target):
            return preferred
        for delta in (0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -6, 6):
            pool = pools[female, child.cohort - target + delta]
            while pool and w.people[pool[-1]].parity == len(dates[pool[-1]]):
                pool.pop()
            for pid in reversed(pool[-12:]):
                if valid(w.people[pid], child, other, target):
                    return pid
        return 0

    # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
    order = Random(f"{w.cfg.seed}/generation-order")
    for p in sorted(w.people.values(), key=lambda x: x.born + order.random() * 15.99):
        if w.time - p.born >= 18:
            weights = births[max(1968, p.cohort)]
            age = rng.choices(list(weights), weights=list(weights.values()))[0]
            for female, role, target in ((True, "mother", age), (False, "father", age + 2)):
                chance = survival(q, female, target, p.cohort, w.cfg.start)
                if chance is None:
                    continue
                if rng.random() >= chance:
                    # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
                    w.log.append(dict(person=p.id, tick=0, event="prior_loss_" + role))
                    continue
                pid = choose(p, female, target, p.mother)
                if not pid:
                    continue
                setattr(p, role, pid)
                dates[pid].append(p.born)
            if p.mother and p.father:
                mother, father = w.people[p.mother], w.people[p.father]
                if mother.partner == father.id:
                    mother.relation_since = father.relation_since = min(
                        mother.relation_since, p.born
                    )
                for a, b in ((p.mother, p.father), (p.father, p.mother)):
                    if b not in w.people[a].coparents:
                        w.people[a].coparents.append(b)
        w.remember(p)
    for pid, children in dates.items():
        # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
        if children:
            parent = w.people[pid]
            first = min(children) - parent.born
            if len(children) == parent.parity:
                parent.first_age = first
                parent.last_birth = max(children)
            else:
                parent.first_age = min(first, parent.first_age)
                parent.last_birth = max(max(children), parent.last_birth)
