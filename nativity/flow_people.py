"""People, settings and household transitions in the uncalibrated flow experiment."""

import json
from collections import Counter
from dataclasses import dataclass, field, fields
from math import expm1, log1p
from random import Random

from .flow_graph import Network, Signals, bounded, validate
from .household_policy import child_transfers, income_based_daily_benefit, reference_child_costs

# @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
ANNUAL = dict(
    meet=0.65,
    split=0.06,
    attempt=0.78,
    conceive=0.75,
    default=0.045,
    die=0.001,
    immigrate=0.006,
    emigrate=0.004,
    move=0.035,
    find_job=0.72,
    lose_job=0.06,
    graduate=0.35,
)
# Conditional on a single event, not repeated each tick.
EVENT = dict(
    loss=0.14,
    termination=0.07,
    twins=0.015,
    planned_cs=0.10,
    emergency_cs=0.10,
    home=0.012,
    transfer=0.20,
    epidural=0.65,
    owner=0.52,
)
ZONES = ("city", "rural")
MOTIVES = {
    "D1": "care and physical fear",
    "D2": "meaning",
    "D3": "identity",
    "D4": "relationship",
    "D5": "social belonging",
    "D6": "economy",
    "D7": "responsibility",
    "D8": "confidence",
    "D9": "experience",
    "D10": "siblings",
}


def tick_probability(annual: float, ticks: int) -> float:
    # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
    return 1.0 if annual == 1 else -expm1(log1p(-annual) / ticks)


@dataclass
class Config:
    # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
    population: int = 500
    start: int = 2024
    years: int = 5
    ticks: int = 12
    seed: int = 71
    cohorts: dict[int, float] = field(default_factory=lambda: {1992: 1, 1996: 2, 2000: 1})
    weights: Signals = field(default_factory=dict)
    fixed: Signals = field(default_factory=dict)
    motives: Signals = field(default_factory=dict)
    rates: Signals = field(default_factory=dict)
    digital: float = 0.65
    digital_end: float | None = None
    split_first: bool = True
    agreement: str = "both"
    # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
    norm_first: float = 0.0
    norm_next: float = 0.0

    @classmethod
    def parse(cls, raw: str) -> "Config":
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        data = json.loads(raw)
        if not isinstance(data, dict) or data.keys() - {f.name for f in fields(cls)}:
            raise ValueError("unknown scenario keys or invalid object")
        if "cohorts" in data:
            if not isinstance(data["cohorts"], dict):
                raise ValueError("cohorts must map birth year to weight")
            data["cohorts"] = {int(k): v for k, v in data["cohorts"].items()}
        return cls(**data)

    def __post_init__(self) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        for n in (self.population, self.start, self.years, self.ticks):
            if type(n) is not int or n < 1:
                raise ValueError("population, start, years and ticks must be positive integers")
        if type(self.seed) is not int or type(self.split_first) is not bool:
            raise ValueError("invalid seed or split_first")
        if self.agreement not in ("both", "mean"):
            raise ValueError("agreement must be both or mean")
        if not self.cohorts or any(
            type(y) is not int or not 0 <= self.start - y <= 110 for y in self.cohorts
        ):
            raise ValueError("specify birth years for ages 0 to 110 at start")
        validate(
            {str(y): v for y, v in self.cohorts.items()}, set(map(str, self.cohorts)), 1e-9, 1e9
        )
        validate({"digital": self.digital}, {"digital"}, 0, 1)
        # @spec SPEC-039#REQ-002 @adr ADR-015#DEC-004
        validate(
            {"norm_first": self.norm_first, "norm_next": self.norm_next},
            {"norm_first", "norm_next"},
            0,
            1,
        )
        if self.digital_end is not None:
            validate({"digital_end": self.digital_end}, {"digital_end"}, 0, 1)
        if not isinstance(self.fixed, dict) or not isinstance(self.weights, dict):
            raise ValueError("fixed and weights must be objects")
        validate(self.motives, set(MOTIVES), 0, 5)
        self.motives = dict.fromkeys(MOTIVES, 1.0) | self.motives
        validate(self.rates, set(ANNUAL) | set(EVENT), 0, 1)
        self.rates = ANNUAL | EVENT | self.rates
        if self.rates["loss"] + self.rates["termination"] > 1:
            raise ValueError("competing pregnancy outcomes exceed one")
        Network(self.weights, self.fixed)


@dataclass(slots=True)
class Pregnancy:
    # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
    start: int
    due: int
    father: int
    route: str
    result: str
    home: bool
    planned_cs: bool
    wants_eda: bool


@dataclass(slots=True)
class Person:
    # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
    id: int
    born: float
    female: bool
    zone: str
    drive: float
    wish: Signals
    birth: Signals
    cohort: int
    motives: dict[str, tuple[float, float]] = field(default_factory=dict)
    partner: int = 0
    mother: int = 0
    father: int = 0
    parity: int = 0
    first_age: float = 0.0
    pregnancy: Pregnancy | None = None
    last_birth: float = -1000.0
    experience: float = 0.5
    restarts: int = 0
    relation_since: float = 0.0
    intention: bool = False
    trying: bool = False
    protected: bool = True
    graduated: bool = False
    student: bool = False
    employed: bool = False
    owner: bool = False
    pay: float = 0.0
    loss: float = 0.0
    replacement: float = 0.0
    savings: float = 0.0
    housing: float = 0.0
    child_cost: float = 0.0
    allowance: float = 0.0
    supplement: float = 0.0
    available: float = 0.0
    alternatives: float = 0.5

    @property
    def household(self) -> int:
        return min(self.id, self.partner) if self.partner else self.id


class Population:
    """Residents and lagged local signals. Newborns and entrants join after exposure."""

    def __init__(self, cfg: Config):
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        self.cfg = cfg
        self.dt = 1 / cfg.ticks
        self.index = 0
        self.time = float(cfg.start)
        self.net = Network(cfg.weights, cfg.fixed)
        self.place = {z: self.net.start("place") for z in ZONES}
        # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
        self.norm = {z: self.net.start("norm") for z in ZONES}
        self.people: dict[int, Person] = {}
        self.next_id = 1
        self.rng = Random(cfg.seed)
        self.rates = {k: tick_probability(cfg.rates[k], cfg.ticks) for k in ANNUAL}
        self.events: Counter[str] = Counter()
        self.regional = {z: Counter[str]() for z in ZONES}
        self.log: list[dict[str, object]] = []
        self.record = False
        self.seed_population()

    @property
    def digital(self) -> float:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        end = self.cfg.digital_end
        if end is None:
            return self.cfg.digital
        fraction = max(0, self.index - 1) / max(1, self.cfg.years * self.cfg.ticks - 1)
        return (1 - fraction) * self.cfg.digital + fraction * end

    def seed_population(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        total = sum(self.cfg.cohorts.values())
        exact = {y: self.cfg.population * w / total for y, w in sorted(self.cfg.cohorts.items())}
        allocation = {y: int(v) for y, v in exact.items()}
        remainder = self.cfg.population - sum(allocation.values())
        for y in sorted(exact, key=lambda y: allocation[y] - exact[y])[:remainder]:
            allocation[y] += 1
        for y, count in allocation.items():
            for _ in range(count):
                self.create(float(y))

    def create(self, born: float, mother: Person | None = None, father: int = 0) -> Person:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        rng = self.rng
        age = self.time - born
        zone = mother.zone if mother else rng.choice(ZONES)
        p = Person(
            self.next_id,
            born,
            rng.random() < 0.5,
            zone,
            rng.random(),
            self.net.start("wish"),
            self.net.start("birth"),
            self.cfg.start + (self.index - 1) // self.cfg.ticks if mother else int(born),
        )
        self.next_id += 1
        if mother:
            p.mother, p.father = mother.id, father
        elif age >= 18:
            p.graduated = age >= 23 and rng.random() < 0.45
            p.employed = age < 67 and rng.random() < 0.8
            p.owner = rng.random() < self.cfg.rates["owner"]
            p.savings = rng.random() * 150_000
        self.people[p.id] = p
        return p

    def event(self, p: Person, kind: str, **details: object) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        self.events[kind] += 1
        self.regional[p.zone][kind] += 1
        if self.record:
            self.log.append(
                dict(
                    person=p.id,
                    tick=self.index,
                    event=kind,
                    location=p.zone,
                    cohort=p.cohort,
                    **details,
                )
            )

    def disconnect(self, p: Person) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        if p.partner:
            q = self.people[p.partner]
            for a in (p, q):
                a.partner = 0
                a.restarts += 1
                a.intention = a.trying = False
                a.protected = True

    def mobility(self) -> int:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        incoming = 0
        for p in list(self.people.values()):
            age = self.time - p.born
            death = bounded(self.cfg.rates["die"] * max(1.0, 2 ** ((age - 45) / 8)))
            incoming += self.rng.random() < self.rates["immigrate"]
            dies = self.rng.random() < tick_probability(death, self.cfg.ticks)
            if dies or self.rng.random() < self.rates["emigrate"]:
                self.event(p, "deaths" if dies else "emigrants")
                if p.pregnancy:
                    self.event(p, "pregnancy_exit", route=p.pregnancy.route)
                self.disconnect(p)
                del self.people[p.id]
        for p in self.people.values():
            if self.time - p.born >= 18 and p.household == p.id:
                if self.rng.random() < self.rates["move"]:
                    p.zone = "city" if p.zone == "rural" else "rural"
                    if p.partner:
                        self.people[p.partner].zone = p.zone
                    self.event(p, "moves", zone=p.zone)
        return incoming

    def local_feedback(self) -> None:
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        for zone, old in self.place.items():
            adults = [
                p for p in self.people.values() if p.zone == zone and 18 <= self.time - p.born < 50
            ]
            if not adults:
                continue
            n = len(adults)
            couples = [p for p in adults if p.partner and p.female]
            parents = [p for p in adults if p.parity]
            # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
            # Composition includes those waiting, trying and expecting a first child.
            self.norm[zone] = self.net.step(
                "norm", self.norm[zone], {"A": 1 - len(parents) / n, "I": old["I"]}, self.dt
            )
            nc = max(1, len(couples))
            urban = zone == "city"
            drives = {
                "P": sum(not p.partner for p in adults) / n,
                "O": 0.62 if urban else 0.40,
                "M": 0.56 if urban else 0.43,
                "U": sum(min(1, p.restarts) for p in adults) / n,
                "W": sum(not p.parity and not p.trying and not p.pregnancy for p in couples) / nc,
                "H": sum(
                    not p.parity
                    and p.employed
                    and self.people[p.partner].employed
                    and not self.people[p.partner].parity
                    for p in couples
                )
                / nc,
                "B": sum(bounded(p.savings / 200000) for p in adults) / n,
                "D": sum(bounded(p.housing / 18000) for p in adults) / n,
                "K": sum(bounded((p.savings + p.pay * 6) / 600000) for p in adults) / n,
                "L": 0.68 if urban else 0.32,
                "N": 1 - sum(self.time - p.last_birth < 6 for p in adults) / n,
                "F": 1 - sum(p.parity >= 3 for p in parents) / max(1, len(parents)),
                "Y": sum(bounded((p.first_age - 20) / 18) for p in parents) / len(parents)
                if parents
                else 0.5,
                "V": 0.58 if urban else 0.44,
                "E": 0.55 if urban else 0.4,
            }
            self.place[zone] = self.net.step("place", old, drives, self.dt)

    def career(self, p: Person) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        age = self.time - p.born
        p.student = age < 26 and not p.graduated
        if p.student and age >= 21 and self.rng.random() < self.rates["graduate"]:
            p.graduated = True
            p.student = False
            self.event(p, "graduations")
        if age >= 67:
            p.employed = False
        elif p.employed:
            p.employed = self.rng.random() >= self.rates["lose_job"]
        else:
            p.employed = self.rng.random() < self.rates["find_job"]
        p.pay = (35000 + 10000 * p.graduated) * (0.4 if p.student else 1.0) if p.employed else 0.0
        p.loss = p.replacement = 0.0
        if self.time - p.last_birth < (0.75 if p.female else 0.25) and p.pay:
            p.loss = p.pay
            p.replacement = income_based_daily_benefit(int(p.pay * 12)) * 365 / 12

    def economy(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        dependents: dict[int, list[int]] = {}
        for p in self.people.values():
            age = self.time - p.born
            if age >= 18:
                self.career(p)
                continue
            guardian = self.people.get(p.mother) or self.people.get(p.father)
            if guardian:
                p.zone = guardian.zone
                dependents.setdefault(guardian.household, []).append(min(215, int(age * 12 + 1e-8)))
        for p in self.people.values():
            if self.time - p.born < 18 or p.id != p.household:
                continue
            adults = [p, self.people[p.partner]] if p.partner else [p]
            children = dependents.get(p.id, [])
            benefit, extra = child_transfers(sum(m < 192 for m in children))
            costs = sum((food or 0) + other for food, other in map(reference_child_costs, children))
            local = self.place[p.zone]
            price = 1_000_000 + 4_000_000 * local["L"]
            cash = sum(a.savings for a in adults)
            owned = any(a.owner for a in adults)
            if not owned and cash >= 0.15 * price:
                # Down payment leaves the liquid account. Track the purchase separately.
                for a in adults:
                    a.savings -= 0.15 * price / len(adults)
                    a.owner = True
                self.event(p, "purchases", price=price)
                owned = True
            housing = (price * 0.04 / 12 + 2500 if owned else 5500 + 8500 * local["L"]) + 900 * len(
                children
            )
            income = sum(0.75 * (a.pay - a.loss + a.replacement) for a in adults)
            left = (
                income
                + benefit
                + extra
                - housing
                - costs
                - len(adults) * (8000 + 3000 * local["D"])
            )
            for a in adults:
                a.savings += left * 12 * self.dt / len(adults)
                a.available = left
                a.housing = housing
                a.allowance, a.supplement = benefit, extra
                a.child_cost = costs
