"""Swedish first-birth inputs, maternal follow-up and a live scaled intervention."""

import csv
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from random import Random

from .flow_events import World
from .flow_people import Config, Person, Pregnancy
from .parity import ORDERS
from .parity_inputs import SOURCE

# @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
type Targets = dict[int, dict[int, int]]


def age_group(age: int) -> int:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    return min(50, max(14, age))


def targets() -> Targets:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    years: Targets = {}
    totals = {}
    with SOURCE.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            y = int(r["year"])
            code = r["age"]
            n = int(r["b1"])
            if code == "TOTAL":
                totals[y] = n
            elif code == "UNK":
                if n:
                    raise ValueError("Unassigned maternal age")
            else:
                age = int({"Y10-14": "14", "Y_GE50": "50"}.get(code, code[1:]))
                cells = years.setdefault(y, {})
                if age in cells or n < 0:
                    raise ValueError("Invalid first-birth cell")
                cells[age] = n
    if set(years) != set(range(2012, 2025)) or any(
        set(c) != set(range(14, 51)) or sum(c.values()) != totals[y] for y, c in years.items()
    ):
        raise ValueError("First-birth margins do not close")
    return years


def schedule(cells: dict[int, int], fraction: float, offset: float) -> list[int]:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    if not 0 < fraction <= 1 or not 0 <= offset < 1 or min(cells.values()) < 0:
        raise ValueError("Invalid first-birth quota")
    ages: list[int] = []
    count = 0
    for age, n in sorted(cells.items()):
        count += n
        while len(ages) + offset < count * fraction:
            ages.append(age)
    return ages


@dataclass
class Histories:
    # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
    first: dict[int, tuple[int, int]] = field(default_factory=dict)
    cells: dict[tuple[int, int], Counter[str]] = field(default_factory=lambda: defaultdict(Counter))
    existing: Counter[str] = field(default_factory=Counter)

    def add(self, pid: int, year: int, age: int, prior: int, count: int) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        if prior == 0:
            if pid in self.first:
                raise ValueError("Two first births")
            self.first[pid] = (year, age_group(age))
            self.cells[self.first[pid]]["n"] += 1
        dest = self.cells[self.first[pid]] if pid in self.first else self.existing
        for i in range(max(prior, 1), prior + count):
            dest[f"{ORDERS[min(i, 3)]}_{year}"] += 1


class TracedWorld(World):
    def __init__(self, cfg: Config) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        super().__init__(cfg)
        self.histories = Histories()

    def resolve(self, p: Person, preg: Pregnancy) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        prior = p.parity
        super().resolve(p, preg)
        if p.parity > prior:
            year = self.cfg.start + (self.index - 1) // self.cfg.ticks
            self.histories.add(p.id, year, year - p.cohort, prior, p.parity - prior)


class LiveWorld(TracedWorld):
    """External first deliveries replace the anonymous first-pregnancy pipeline."""

    def __init__(self, cfg: Config, source: Targets, fraction: float) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        if cfg.clock != "continuous":
            raise ValueError("Continuous clock required")
        super().__init__(cfg)
        self.actual: Counter[tuple[int, int]] = Counter()
        self.requested: Counter[tuple[int, int]] = Counter()
        self.fallback: Counter[int] = Counter()
        self.unlinked: Counter[int] = Counter()
        self.slots: dict[int, list[tuple[float, int]]] = defaultdict(list)
        for p in self.people.values():
            if p.female and not p.parity:
                p.pregnancy = None
                p.trying = p.intention = False
                if p.partner:
                    partner = self.people[p.partner]
                    partner.trying = partner.intention = False
        for y in range(cfg.start, cfg.start + cfg.years):
            rng = Random(f"first/year/{y}")
            phases = list(range(24))
            rng.shuffle(phases)
            offset = (phases[(cfg.seed - 701) % 24] + rng.random()) / 24
            timing = Random(f"first/time/{y}/{cfg.seed}")
            for age in schedule(source[y], fraction, offset):
                time = timing.random()
                tick = (y - cfg.start) * cfg.ticks + int(time * cfg.ticks) + 1
                self.slots[tick].append((y + time, age))
                self.requested[y, age] += 1

    def decide(self, p: Person, q: Person, resume: float = 0.0) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        if p.parity:
            super().decide(p, q, resume)

    def conceive(self, p: Person, q: Person | None, route: str, offset: float) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        if p.parity:
            super().conceive(p, q, route, offset)

    def outcomes(self) -> None:
        # @spec SPEC-063#REQ-001 @adr ADR-037#DEC-001
        y = self.cfg.start + (self.index - 1) // self.cfg.ticks
        pools: dict[int, list[Person]] = defaultdict(list)
        for p in self.people.values():
            if p.female and p.parity == 0 and 14 <= y - p.cohort <= 50:
                pools[y - p.cohort].append(p)
        rng = Random(f"first/delivery/{self.cfg.seed}/{self.index}")
        for at, age in sorted(self.slots[self.index]):
            use = age if age in pools else min(pools, key=lambda a: (abs(a - age), a))
            if use != age:
                self.fallback[y] += 1
            pool = pools[use]
            eligible = [p for p in pool if p.partner and p.relation_since <= at - 0.75]
            mother = rng.choice(eligible or pool)
            pool.remove(mother)
            if not pool:
                del pools[use]
            father = mother.partner if eligible else 0
            self.unlinked[y] += int(not father)
            self.actual[y, use] += 1
            rates = self.cfg.rates
            mother.pregnancy = Pregnancy(
                self.index,
                self.index,
                father,
                "external",
                "live",
                rng.random() < rates["home"],
                rng.random() < rates["planned_cs"],
                rng.random() < rates["epidural"],
                at - 0.75,
                at,
            )
        super().outcomes()
