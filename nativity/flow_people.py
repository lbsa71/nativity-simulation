"""People, settings and household transitions in the uncalibrated flow experiment."""

import json
from collections import Counter
from dataclasses import dataclass, field, fields
from math import expm1, log1p
from random import Random

from .disturbance import Shock, adjust, check, exposure
from .flow_graph import Network, Signals, bounded, validate
from .household_policy import child_transfers, income_based_daily_benefit, reference_child_costs
from .waiting_response import Waiting
from .warmup import Warmup

# @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
FAMILY = dict(
    marry=0.15,
    divorce=0.03,
    risk_match=0.2,
    risk_readiness=0.06,
    shared_child=0.08,
    # @spec SPEC-040#REQ-002 @adr ADR-016#DEC-001
    solo=0.012,
    ivf_share=0.48,
    ivf_success=0.2,
    iui_success=0.16,
    # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
    shared_care=0.5,
    maintenance=1700.0,
)

# @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
# @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
STOPPING = dict(
    stop0=0.04,
    stop1=0.12,
    stop2=0.46,
    stop3=0.64,
    stop4=0.70,
    pause=0.15,
    reopen=0.015,
    sensitivity=0.25,
)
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
    # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
    family: Signals | None = None
    # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
    clock: str = "step"
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    opening: str | None = None
    # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
    stopping: Signals | None = None
    # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
    opening_shift: int = 0
    attempt_scale: float = 1.0
    # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
    shocks: list[Shock] = field(default_factory=list)
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    migration: str = "free"
    # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
    ancestry: bool | None = None
    # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
    warmup: str = "none"
    warmup_limit: int = 140
    # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
    opening_variant: str = "base"
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    age_model: Signals | None = None
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    parity_hazards: list[float] | None = None
    # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
    sibling_wait_months: Signals | None = None
    # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
    fecundability: Signals | None = None
    # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
    waiting_response: Signals | None = None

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
        # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
        check(self.shocks, self.ticks)
        # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
        if self.fecundability is not None:
            from .fecundability import check as check_fertility

            check_fertility(self.fecundability)
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        if self.waiting_response is not None:
            from .waiting_response import check as check_waiting

            check_waiting(self.waiting_response)
        # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
        if self.parity_hazards is not None:
            if not isinstance(self.parity_hazards, list) or len(self.parity_hazards) != 4:
                raise ValueError("Four maternal parity hazard multipliers required")
            validate({str(i): x for i, x in enumerate(self.parity_hazards)}, set("0123"), 0.15, 6)
        # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
        if self.sibling_wait_months is not None:
            from .spacing import KEYS

            if self.clock != "continuous":
                raise ValueError("Sibling waits require continuous event times")
            validate(self.sibling_wait_months, set(KEYS), 6, 120)
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        if self.age_model is not None:
            from .age_model import options as age_options

            self.age_model = age_options(self.age_model, self.clock)
        # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
        if self.opening_variant != "base" and (
            not self.opening
            or self.opening_variant not in ("old", "young", "rich", "poor", "high", "low")
        ):
            raise ValueError("invalid Swedish opening variant")
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        if (
            self.warmup not in ("none", "residents", "deaths")
            or type(self.warmup_limit) is not int
            or self.warmup_limit < 1
        ):
            raise ValueError("use none, residents or deaths and a positive warmup_limit")
        if self.warmup != "none" and self.migration != "free":
            raise ValueError("warmup exceeds dated migration coverage")
        # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
        if self.ancestry is None:
            self.ancestry = bool(self.opening)
        if type(self.ancestry) is not bool or (self.ancestry and not self.opening):
            raise ValueError("ancestry needs a Swedish opening and a boolean")
        if type(self.seed) is not int or type(self.split_first) is not bool:
            raise ValueError("invalid seed or split_first")
        # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
        if self.stopping is not None:
            if not isinstance(self.stopping, dict):
                raise ValueError("stopping must be an object")
            validate(self.stopping, set(STOPPING), 0, 1)
            self.stopping = STOPPING | self.stopping
        if self.clock not in ("step", "continuous"):
            raise ValueError("clock must be step or continuous")
        if self.agreement not in ("both", "mean"):
            raise ValueError("agreement must be both or mean")
        # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
        # @spec SPEC-048#REQ-001 @adr ADR-022#DEC-001
        if type(self.opening_shift) is not int or self.opening_shift not in (0, 1):
            raise ValueError("opening_shift must be 0 or 1")
        validate({"attempt_scale": self.attempt_scale}, {"attempt_scale"}, 0, 2)
        if not self.opening and (self.opening_shift or self.attempt_scale != 1):
            raise ValueError("opening adjustments require a Swedish start")
        # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
        if (
            self.migration not in ("given", "free", "pooled")
            or self.migration != "free"
            and (
                # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
                self.opening not in ("SE2012", "SE2016", "SE2020")
                # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
                or self.start + self.years > 2025
                or any("immigrate" in shock or "emigrate" in shock for shock in self.shocks)
            )
        ):
            raise ValueError(
                "given migration needs a 2012, 2016 or 2020 start, no shocks, end by 2024"
            )
        if self.opening is not None and (
            # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
            (self.opening, self.start)
            not in (("SE2012", 2012), ("SE2016", 2016), ("SE2020", 2020), ("SE2024", 2024))
            or self.family is None
            or self.cohorts != {1992: 1, 1996: 2, 2000: 1}
        ):
            raise ValueError("Swedish start requires matching year, family and no cohort override")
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
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        if self.family is not None:
            if not isinstance(self.family, dict):
                raise ValueError("family must be an object or null")
            options = FAMILY | self.family
            validate({k: v for k, v in options.items() if k != "maintenance"}, set(FAMILY), 0, 1)
            # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
            validate({"maintenance": options["maintenance"]}, {"maintenance"}, 0, 1e6)
            self.family = options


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
    # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
    conceived_at: float | None = None
    end_at: float | None = None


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
    # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
    waiting: Waiting | None = None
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
    # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
    married: bool = False
    parental_splits: int = 0
    coparents: list[int] = field(default_factory=list)
    splits: int = 0
    # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
    shared_care: bool = False
    maintenance: float = 0
    # @spec SPEC-047#REQ-001 @adr ADR-021#DEC-001
    plan: str = "open"
    reviewed: int = -1
    resume_at: float | None = None
    # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
    warmup: bool = False
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    perceived_shift: float = 0.0
    menopause: float = 51.5

    @property
    def household(self) -> int:
        return min(self.id, self.partner) if self.partner else self.id


@dataclass
class ChildBudget:
    # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
    spaces: int = 0
    costs: float = 0
    allowance: float = 0
    supplement: float = 0
    maintenance: float = 0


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
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        self.parents: dict[int, set[int]] = {}
        # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
        self.observed_splits = dict.fromkeys(ZONES, 0.0)
        self.just_split: set[int] = set()
        self.next_id = 1
        self.rng = Random(cfg.seed)
        self.rates = {k: tick_probability(cfg.rates[k], cfg.ticks) for k in ANNUAL}
        # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
        if cfg.migration != "free":
            self.rates["immigrate"] = self.rates["emigrate"] = 0.0
        self.events: Counter[str] = Counter()
        self.regional = {z: Counter[str]() for z in ZONES}
        self.log: list[dict[str, object]] = []
        self.record = False
        self.seed_population()
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        self.burn = Warmup(cfg.warmup, len(self.people)) if cfg.warmup != "none" else None
        if self.burn:
            for p in self.people.values():
                p.warmup = True

    @property
    def finished(self) -> bool:
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        start = 0
        if self.burn:
            if self.burn.study_tick is None:
                return self.burn.status != "waiting"
            start = self.burn.study_tick
        return self.index >= start + self.cfg.years * self.cfg.ticks

    @property
    def boundary(self) -> bool:
        # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
        return self.burn is not None and self.index == self.burn.study_tick

    @property
    def digital(self) -> float:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        end = self.cfg.digital_end
        if end is None:
            return self.cfg.digital
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        start = self.burn.study_tick if self.burn else 0
        if start is None:
            return self.cfg.digital
        fraction = max(0, self.index - start - 1) / max(1, self.cfg.years * self.cfg.ticks - 1)
        return (1 - fraction) * self.cfg.digital + fraction * end

    def seed_population(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
        if self.cfg.opening:
            from .sweden import seed

            seed(self)
            # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
            if self.cfg.ancestry:
                from .ancestry import link

                link(self)
            for child in self.people.values():
                for pid in (child.mother, child.father):
                    if pid:
                        self.log.append(
                            dict(person=pid, tick=0, event="initial_child", partner=child.id)
                        )
            return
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
            self.cfg.start + (self.index - 1) // self.cfg.ticks
            if mother and self.cfg.clock == "step"
            else int(born),
        )
        # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
        if self.cfg.age_model:
            draws = Random(f"{self.cfg.seed}/age/{p.id}")
            p.perceived_shift = draws.gauss(0, 2)
            p.menopause = min(57, max(40, draws.gauss(51.5, 3)))
        self.next_id += 1
        if mother:
            p.mother, p.father = mother.id, father
            # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
            if father and self.cfg.family:
                p.shared_care = (
                    Random(f"{self.cfg.seed}/care/{p.id}").random() < self.cfg.family["shared_care"]
                )
        elif age >= 18:
            p.graduated = age >= 23 and rng.random() < 0.45
            p.employed = age < 67 and rng.random() < 0.8
            p.owner = rng.random() < self.cfg.rates["owner"]
            p.savings = rng.random() * 150_000
        self.people[p.id] = p
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        if mother and self.cfg.ancestry:
            self.remember(p)
        return p

    def remember(self, p: Person) -> None:
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        if p.mother or p.father:
            self.parents[p.id] = {p.mother, p.father} - {0}

    def ancestors(self, p: Person) -> set[int]:
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        parents = self.parents.get(p.id, set())
        return parents.union(*(self.parents.get(i, set()) for i in parents))

    def related(self, a: Person, b: Person) -> bool:
        # @spec SPEC-053#REQ-002 @adr ADR-027#DEC-002
        from .ancestry import close_kin

        return close_kin(a.id, self.ancestors(a), b.id, self.ancestors(b))

    def event(self, p: Person, kind: str, **details: object) -> None:
        # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        if p.warmup and self.burn:
            self.burn.depart(kind)
        self.events[kind] += 1
        self.regional[p.zone][kind] += 1
        if self.record:
            # @spec SPEC-045#REQ-001 @adr ADR-019#DEC-001
            if self.cfg.clock == "continuous":
                details.setdefault("at", self.time)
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
                # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
                a.married = False
                a.partner = 0
                a.restarts += 1
                a.intention = a.trying = False
                # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
                a.waiting = None
                a.protected = True

    def mobility(self) -> int:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        incoming = 0
        for p in list(self.people.values()):
            age = self.time - p.born
            death = bounded(self.cfg.rates["die"] * max(1.0, 2 ** ((age - 45) / 8)))
            # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
            entry, leave = self.rates["immigrate"], self.rates["emigrate"]
            mortality = tick_probability(death, self.cfg.ticks)
            if self.cfg.shocks:
                factors = exposure(self.cfg.shocks, self.time, age, p.female)
                entry = adjust(entry, factors.get("immigrate", 1))
                leave = adjust(leave, factors.get("emigrate", 1))
                mortality = adjust(mortality, factors.get("die", 1))
            incoming += self.rng.random() < entry
            dies = self.rng.random() < mortality
            if dies or self.rng.random() < leave:
                self.event(p, "deaths" if dies else "emigrants", partner=p.partner)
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
                    self.event(p, "moves", zone=p.zone, partner=p.partner)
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
            # @spec SPEC-040#REQ-001 @adr ADR-016#DEC-001
            if self.cfg.family:
                self.observed_splits[zone] = sum(a.splits > 0 for a in adults) / n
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

    def child_budgets(self) -> dict[int, ChildBudget]:
        # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
        homes: dict[int, ChildBudget] = {}
        eligible: dict[int, list[int]] = {}
        family = self.cfg.family
        for p in self.people.values():
            age = self.time - p.born
            if age >= 18:
                self.career(p)
                continue
            father = self.people.get(p.father)
            guardian = self.people.get(p.mother) or father
            if not guardian:
                continue
            p.zone = guardian.zone
            months = min(215, int(age * 12 + 1e-8))
            food, other = reference_child_costs(months)
            cost = (food or 0) + other
            primary = guardian.household
            main = homes.setdefault(primary, ChildBudget())
            main.spaces += 1
            main.costs += cost
            second = primary
            if family and father and father.household != primary:
                alternate = homes.setdefault(father.household, ChildBudget())
                if p.shared_care:
                    second = father.household
                    main.costs -= cost / 2
                    alternate.costs += cost / 2
                    alternate.spaces += 1
                else:
                    main.maintenance += family["maintenance"]
                    alternate.maintenance -= family["maintenance"]
            if months < 192:
                eligible.setdefault(primary, []).append(second)
        # One benefit calculation per primary home, prorated by residence.
        # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
        for home, others in eligible.items():
            base, extra = child_transfers(len(others))
            homes[home].allowance += base
            homes[home].supplement += extra
            for alt in others:
                if alt != home:
                    for key, sign in ((home, -1), (alt, 1)):
                        homes[key].allowance += sign * base / (2 * len(others))
                        homes[key].supplement += sign * extra / (2 * len(others))
        return homes

    def economy(self) -> None:
        # @spec SPEC-038#REQ-002 @adr ADR-015#DEC-002
        budgets = self.child_budgets()
        for p in self.people.values():
            if self.time - p.born < 18 or p.id != p.household:
                continue
            adults = [p, self.people[p.partner]] if p.partner else [p]
            # @spec SPEC-040#REQ-003 @adr ADR-016#DEC-002
            budget = budgets.get(p.id, ChildBudget())
            benefit, extra = budget.allowance, budget.supplement
            costs = budget.costs
            local = self.place[p.zone]
            price = 1_000_000 + 4_000_000 * local["L"]
            cash = sum(a.savings for a in adults)
            owned = any(a.owner for a in adults)
            if not owned and cash >= 0.15 * price:
                # Down payment leaves the liquid account. Track the purchase separately.
                for a in adults:
                    a.savings -= 0.15 * price / len(adults)
                    a.owner = True
                self.event(p, "purchases", price=price, partner=p.partner)
                owned = True
            housing = (
                price * 0.04 / 12 + 2500 if owned else 5500 + 8500 * local["L"]
            ) + 900 * budget.spaces
            income = sum(0.75 * (a.pay - a.loss + a.replacement) for a in adults)
            left = (
                income
                + budget.maintenance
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
                a.maintenance = budget.maintenance
