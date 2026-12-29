"""Maternal spells after reaching one or two live children."""

from collections import Counter, defaultdict
from dataclasses import dataclass, field

from .age_panel import Row
from .flow_people import Person, Population

# @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
STARTS = {"attempts", "ivf_starts", "iui_starts"}
EXITS = {"deaths", "emigrants"}
ENDS = EXITS | {"deliveries"}
EVENTS = STARTS | ENDS | {"loss", "termination", "separations"}


@dataclass
class Spell:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    prior: int
    at: float
    age: int
    partner: bool
    state: str = "birth"
    since: float = 0.0
    multiple: bool = False
    history: list[tuple[str, float]] = field(default_factory=list)

    def add(self, kind: str, at: float) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        if at < self.at - 1e-8:
            raise ValueError("Event predates spell")
        self.history.append((kind, at))

    def counts(self, months: int) -> dict[str, int]:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        events = [k for k, t in self.history if t <= self.at + months / 12 + 1e-9]
        kinds = set(events)
        starts = sum(k in STARTS for k in events) + int(self.state == "trying")
        pregnancies = sum(k.endswith("_conceptions") for k in events) + int(
            self.state == "pregnant"
        )
        delivery = "deliveries" in kinds
        exit_ = bool(kinds & EXITS)
        if delivery and not pregnancies:
            raise ValueError("Delivery without pregnancy")
        return dict(
            n=1,
            attempt=int(starts > 0),
            unassisted_attempt=int("attempts" in kinds),
            assisted=int(bool(kinds & {"ivf_starts", "iui_starts"})),
            pregnant=int(pregnancies > 0),
            delivery=int(delivery),
            exit=int(exit_),
            loss=int("loss" in kinds),
            termination=int("termination" in kinds),
            retry=int(starts >= 2),
            repeat_pregnancy=int(pregnancies >= 2),
            without_attempt=int(delivery and not starts and self.state != "pregnant"),
            default_pregnancy=int("default_conceptions" in kinds),
            separation=int("separations" in kinds),
            multiple=int(self.multiple),
            attempt_no_pregnancy=int(starts > 0 and not pregnancies),
            pregnancy_no_birth=int(pregnancies > 0 and not delivery),
            no_attempt_or_pregnancy=int(not (starts or pregnancies)),
        )


@dataclass
class Tracker:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    current: dict[int, Spell] = field(default_factory=dict)
    all: list[Spell] = field(default_factory=list)

    def begin(self, pid: int, spell: Spell) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        self.current[pid] = spell
        self.all.append(spell)

    def event(
        self,
        pid: int,
        kind: str,
        at: float,
        *,
        prior: int = 0,
        children: int = 0,
        born: float = 0.0,
        partner: bool = False,
    ) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        if pid in self.current:
            spell = self.current[pid]
            spell.add(kind, at)
            if kind in ENDS:
                self.current.pop(pid)
        if kind == "deliveries" and prior + children in (1, 2):
            self.begin(
                pid, Spell(prior + children, at, int(at - born), partner, multiple=children > 1)
            )

    def observe(self, w: Population) -> None:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        if w.index == 0:
            for p in residents(w):
                state = "pregnant" if p.pregnancy else "trying" if p.trying else "idle"
                self.begin(
                    p.id,
                    Spell(
                        p.parity,
                        w.time,
                        int(w.time - p.born),
                        bool(p.partner),
                        state,
                        w.time - p.last_birth,
                    ),
                )
            return
        for e in w.log:
            kind = str(e["event"])
            if kind not in EVENTS and not kind.endswith("_conceptions"):
                continue
            pid = int(str(e["person"]))
            at = float(str(e["at"]))
            if kind == "deliveries":
                mother = w.people.get(pid)
                self.event(
                    pid,
                    kind,
                    at,
                    prior=int(str(e["prior"])),
                    children=int(str(e["children"])),
                    born=mother.born if mother else float(str(e["cohort"])),
                    partner=bool(mother and mother.partner and mother.relation_since <= at),
                )
            else:
                self.event(pid, kind, at)

    def summarize(self) -> list[Row]:
        # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
        totals: dict[tuple[str, int, int, str], Counter[str]] = defaultdict(Counter)
        for s in self.all:
            opening = s.state != "birth"
            if not opening and not 2012 <= s.at < 2017:
                continue
            group = "opening" if opening else "birth"
            labels = [
                "all",
                "under30" if s.age < 30 else "30-34" if s.age < 35 else "35plus",
                "partner" if s.partner else "single",
            ]
            if opening:
                labels.extend([s.state, "recent" if s.since < 3 else "older"])
            elif s.multiple:
                labels.append("twins")
            for m in (12, 36) if opening else (12, 24, 36, 60, 96):
                counts = s.counts(m)
                for label in labels:
                    totals[group, s.prior, m, label].update(counts)
        return [
            dict(group=g, prior=k, months=m, label=label, **v)
            for (g, k, m, label), v in sorted(totals.items())
        ]


def residents(w: Population) -> list[Person]:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    return [
        p
        for p in w.people.values()
        if p.female and 18 <= w.time - p.born < 50 and p.parity in (1, 2)
    ]
