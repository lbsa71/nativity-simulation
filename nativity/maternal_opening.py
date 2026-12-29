"""Reconstruct prior deliveries before starting a Swedish conditional replay."""

from collections import Counter, defaultdict
from random import Random

from .flow_people import Person, Population
from .maternal_hfd import AGES, Bank, History, quotas


def assign(
    women: list[Person], start: int, stock: dict[int, list[int]], bank: Bank, rng: Random
) -> tuple[dict[int, History], int]:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    groups: dict[int, list[Person]] = defaultdict(list)
    for p in women:
        age = start - 1 - p.cohort
        if p.female and age in AGES:
            groups[age].append(p)
    histories: dict[int, History] = {}
    missing = 0
    for age, group in sorted(groups.items()):
        group.sort(key=lambda p: (p.parity, p.last_birth, rng.random()))
        sample = quotas(stock[age], len(group), rng.random())
        for p, k in zip(group, sample, strict=True):
            draw = rng.random()
            if k == 0:
                h: History = ()
            elif records := bank.get((age, k)):
                h = records[int(draw * len(records))]
            else:
                missing += 1
                h = tuple(start - 1 - 2 * j for j in reversed(range(k)))
            if min(4, len(h)) != k or (h and (h[0] - p.cohort < 15 or h[-1] >= start)):
                raise ValueError("Invalid prior delivery history")
            histories[p.id] = h
    return histories, missing


def relink(w: Population, histories: dict[int, History], rng: Random) -> Counter[str]:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    slots: dict[int, list[int]] = defaultdict(list)
    dates: dict[tuple[int, int], float] = {}
    for pid, h in histories.items():
        for year in h:
            dates[pid, year] = year + 0.5
            if year >= w.cfg.start - 18:
                slots[year].append(pid)
    stats: Counter[str] = Counter(slots=sum(map(len, slots.values())))
    fathers = {w.people[pid].partner for pid in histories if w.people[pid].partner}
    before: Counter[int] = Counter()
    children: dict[int, list[Person]] = defaultdict(list)
    for p in w.people.values():
        if p.father in fathers:
            before[p.father] += 1
        if w.time - p.born < 18 and (p.mother in histories or not (p.mother or p.father)):
            children[p.cohort].append(p)
    for year, group in sorted(children.items()):
        # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
        available = slots[year]
        rng.shuffle(available)
        group.sort(key=lambda c: (c.mother not in available, not c.mother, not c.father))
        for child in group:
            if not available:
                child.mother = 0
                child.shared_care = False
                continue
            if child.mother in available:
                pid = child.mother
                available.remove(pid)
            else:
                pid = available.pop()
            mother = w.people[pid]
            child.mother = pid
            child.zone = mother.zone
            dates[pid, year] = child.born
            stats["matched"] += 1
            q = w.people.get(mother.partner)
            if q and 16 <= child.born - q.born < 65:
                child.father = q.id
                q.relation_since = mother.relation_since = min(mother.relation_since, child.born)
                child.shared_care = rng.random() < (w.cfg.family or {}).get("shared_care", 0.0)
            else:
                child.father = 0
                child.shared_care = False
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    by_father: dict[int, list[float]] = defaultdict(list)
    shared: set[tuple[int, int]] = set()
    for p in w.people.values():
        if w.time - p.born < 18 and not (p.mother or p.father):
            stats["unlinked"] += 1
        if p.father in fathers:
            by_father[p.father].append(p.born)
            shared.add((p.mother, p.father))
    for pid, h in histories.items():
        p = w.people[pid]
        p.parity = len(h)
        p.first_age = dates[pid, h[0]] - p.born if h else 0.0
        p.last_birth = dates[pid, h[-1]] if h else -1000.0
        p.coparents.clear()
        if p.partner:
            q = w.people[p.partner]
            resident = by_father[q.id]
            older = q.parity - before[q.id]
            q.parity = older + len(resident)
            if not older:
                q.first_age = min(resident) - q.born if resident else 0.0
            q.last_birth = (
                max(resident)
                if resident
                else (q.born + q.first_age + 1.5 * (older - 1) if older else -1000.0)
            )
            q.coparents.clear()
            if (pid, q.id) in shared:
                p.coparents.append(q.id)
                q.coparents.append(pid)
    return stats


def distribution(w: Population) -> Counter[tuple[int, int, int]]:
    # @spec SPEC-064#REQ-001 @adr ADR-038#DEC-001
    return Counter(
        (
            w.cfg.start - 1 - p.cohort,
            min(p.parity, 4),
            int(w.time - p.last_birth) if p.parity else -1,
        )
        for p in w.people.values()
        if p.female and w.cfg.start - 1 - p.cohort in AGES
    )
