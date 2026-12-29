"""A synthetic Swedish opening stock. Margins are observed, links are inferred."""

import csv
from collections import defaultdict
from collections.abc import Callable
from math import ceil, exp, log1p
from pathlib import Path
from random import Random

from .flow_people import Person, Population, Pregnancy

# @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
type Row = dict[str, float]
ROLES = ("spouse", "spouse_kids", "cohab", "cohab_kids", "single_kids")


def load(start: int = 2024) -> list[Row]:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    with Path(__file__).with_name(f"se{start}.csv").open(encoding="utf-8") as stream:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]


def allocate(rows: list[Row], n: int, rng: Random) -> list[Row]:
    """Systematic sampling from single-year age and sex counts."""
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    step = sum(r["population"] for r in rows) / n
    point = rng.random() * step
    result: list[Row] = []
    cumulative = 0.0
    for row in sorted(rows, key=lambda x: -x["age"]):
        cumulative += row["population"]
        while point < cumulative and len(result) < n:
            result.append(row)
            point += step
    return result


def partners(
    w: Population, groups: dict[tuple[str, bool], list[Person]], rng: Random
) -> list[Person]:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    parents = []
    for role in ROLES[:-1]:
        women, men = groups[role, True], groups[role, False]
        count = min(len(women), len(men))

        def ordered(group: list[Person], count: int) -> list[Person]:
            # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
            return sorted(rng.sample(group, count), key=lambda p: p.born + rng.gauss(0, 2))

        for a, b in zip(ordered(women, count), ordered(men, count), strict=True):
            if abs(a.born - b.born) > 15:
                continue
            a.partner, b.partner = b.id, a.id
            a.married = b.married = role.startswith("spouse")
            b.zone = a.zone
            earliest = max(a.born, b.born) + 18
            a.relation_since = b.relation_since = rng.uniform(earliest, w.time)
            if role.endswith("_kids"):
                parents.append(a)
    return parents


def link_children(
    w: Population,
    singles: list[Person],
    pairs: list[Person],
    minors: list[tuple[Person, bool]],
    rng: Random,
    rows: list[Row],
) -> None:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    pools: dict[tuple[bool, int, int], list[Person]] = defaultdict(list)
    by_age = {(int(r["sex"]), int(r["age"])): r for r in rows}
    capacity_rng = Random(f"{w.cfg.seed}/sibships")
    for is_single, group in ((True, singles), (False, pairs)):
        for adult in group:
            age = int(w.time - adult.born)
            row = by_age[2 if adult.female else 1, max(25, age)]
            prefix = "single" if is_single else "pair"
            weights = [row[prefix + str(i)] for i in (1, 2, 3)]
            goal = capacity_rng.choices((1, 2, 3), weights=weights)[0] if sum(weights) else 1
            pools[is_single, age, goal].append(adult)
    for group in pools.values():
        rng.shuffle(group)
    for child, single in minors:
        # Prefer households with no minor yet and plausible age at birth.
        target = int(w.time - child.born + rng.gauss(31, 4))
        choices = []
        for (alone, age, goal), group in pools.items():
            if not group or abs(age - target) > 15:
                continue
            adult = group[-1]
            parents = [adult] + ([w.people[adult.partner]] if adult.partner else [])
            if not all(16 <= child.born - a.born < (49 if a.female else 65) for a in parents):
                continue
            if adult.parity and child.born - adult.last_birth < 1.25:
                continue
            overflow = max(0, adult.parity + 1 - goal)
            score = (
                abs(age - target)
                + adult.parity * 2
                + 12 * (alone != single)
                + (28 if goal == 1 else 12) * overflow
            )
            choices.append((score, adult.id, group))
        if not choices:
            continue
        _, _, pool = min(choices)
        adult = pool.pop()
        child.zone = adult.zone
        child.mother = adult.id if adult.female else 0
        child.father = adult.partner if adult.female else adult.id
        if child.father and child.mother:
            mate = w.people[adult.partner]
            adult.relation_since = mate.relation_since = min(adult.relation_since, child.born)
            child.shared_care = rng.random() < (w.cfg.family or {})["shared_care"]
        for pid in (child.mother, child.father):
            if pid:
                parent = w.people[pid]
                if not parent.parity:
                    parent.first_age = child.born - parent.born
                parent.parity += 1
                parent.last_birth = child.born
                if parent.partner and not parent.coparents:
                    parent.coparents.append(parent.partner)
        pool.insert(0, adult)


def prior_children(p: Person, expected: float, now: float, rng: Random) -> None:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    if not expected:
        return
    # An illustrative mixture of zero and positive counts, with the supplied mean.
    available = now - p.born - 18
    if available < 15 or rng.random() < 0.15:
        return
    count = min(int(expected / 0.85 + rng.random()), 1 + int((available - 15) / 1.5))
    if count:
        first = min(available - 1.5 * (count - 1), max(15.0, rng.gauss(27, 4)))
        p.first_age = min(first, p.first_age) if p.parity else first
        p.parity += count
        p.last_birth = max(p.last_birth, p.born + first + 1.5 * (count - 1))


def pending(w: Population, p: Person, rate: float, rng: Random) -> None:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    if not rate or not 18 <= w.time - p.born < 50:
        return
    r = w.cfg.rates
    live = 1 - r["loss"] - r["termination"]
    if live <= 0:
        return
    weights = [live * 0.75, r["loss"] * 0.25, r["termination"] * 0.25]
    prevalence = rate * sum(weights) / (live * (1 + r["twins"]))
    if rng.random() >= prevalence:
        return
    result = rng.choices(["live", "loss", "termination"], weights=weights)[0]
    duration = 0.75 if result == "live" else 0.25
    conceived = w.time - rng.random() * duration
    if p.last_birth + 0.5 > conceived:
        return
    end = conceived + duration
    father = p.partner if p.relation_since <= conceived else 0
    p.pregnancy = Pregnancy(
        0,
        ceil((end - w.time) * w.cfg.ticks),
        father,
        "opening",
        result,
        rng.random() < r["home"],
        rng.random() < r["planned_cs"],
        rng.random() < r["epidural"],
        conceived,
        end,
    )


def attempts(w: Population, rows: list[Row]) -> None:
    """Stationary stock approximation from prior birth flows and waiting times."""
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    rng = Random(f"{w.cfg.seed}/existing attempts")
    r = w.cfg.rates
    live = (1 - r["loss"] - r["termination"]) * (1 + r["twins"])
    if not live or not r["conceive"]:
        return
    demand: dict[int, float] = defaultdict(float)
    eligible: dict[int, list[Person]] = defaultdict(list)
    for p, row in zip(w.people.values(), rows, strict=True):
        age = int(row["age"])
        if not p.female or not 18 <= age < 50:
            continue
        rate = r["conceive"] * exp(-(((age - 27) / 13) ** 2))
        if rate < 1:
            demand[age] += row["birth_rate"] / live / (-log1p(-rate))
        if p.partner and not p.pregnancy and p.last_birth + 0.5 <= w.time:
            eligible[age].append(p)
    for age, group in eligible.items():
        for p in group:
            # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
            if rng.random() < w.cfg.attempt_scale * demand[age] / len(group):
                for a in (p, w.people[p.partner]):
                    a.trying = a.intention = True
                    a.protected = False
                    a.reviewed = a.parity


def seed(w: Population, rebuild: Callable[[Population], None] | None = None) -> None:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    rng = Random(f"{w.cfg.seed}/{w.cfg.opening}")
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    margins = load(w.cfg.start)
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    if w.cfg.opening_shift:
        rates = {(r["sex"], r["age"]): r["birth_rate"] for r in margins}
        for r in margins:
            r["birth_rate"] = rates.get((r["sex"], r["age"] + 1), 0.0)
    # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
    variant = w.cfg.opening_variant
    if variant in ("young", "old"):
        for r in margins:
            if 18 <= r["age"] < 35 if variant == "young" else r["age"] >= 65:
                for key in ("population", "single_home", *ROLES):
                    r[key] *= 3
    rows = allocate(margins, w.cfg.population, rng)
    groups: dict[tuple[str, bool], list[Person]] = defaultdict(list)
    minors = []
    for r in rows:
        person = w.create(w.time - r["age"] - rng.random())
        person.female = r["sex"] == 2
        if r["age"] < 18:
            minors.append((person, rng.random() < r["single_home"] / r["population"]))
        else:
            draw = rng.random() * r["population"]
            for role in ROLES:
                draw -= r[role]
                if draw < 0:
                    groups[role, person.female].append(person)
                    break
    pairs = partners(w, groups, rng)
    singles = groups["single_kids", True] + groups["single_kids", False]
    link_children(w, singles, pairs, sorted(minors, key=lambda x: x[0].born), rng, margins)
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    draws = []
    for person, row in zip(w.people.values(), rows, strict=True):
        prior_children(person, row["older_mean"], w.time, rng)
        if rebuild and person.female and 18 <= w.time - person.born < 50:
            draws.append((person, row["birth_rate"], rng.getstate()))
        pending(w, person, row["birth_rate"], rng)
    if rebuild:
        # Keep the original pregnancy draws but reevaluate temporal eligibility.
        rebuild(w)
        for person, rate, state in draws:
            person.pregnancy = None
            rng.setstate(state)
            pending(w, person, rate, rng)
    attempts(w, rows)
    # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
    if variant in ("high", "low", "poor", "rich"):
        for person in w.people.values():
            if w.time - person.born < 18:
                continue
            if variant in ("rich", "poor"):
                person.savings = 600000.0 if variant == "rich" else 0.0
            else:
                person.wish["F"], person.wish["G"] = (
                    (0.95, 0.05) if variant == "high" else (0.05, 0.95)
                )
