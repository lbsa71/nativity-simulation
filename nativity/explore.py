"""Read-only, compact snapshots and a per-person event index for local replay."""

import json
from collections.abc import Container, Iterator
from dataclasses import asdict
from typing import Any, cast

from .flow_events import World
from .flow_people import Person
from .naming import NameBook

# @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
FIELDS = (
    "zone",
    "partner",
    "married",
    "parity",
    "student",
    "employed",
    "pay",
    "loss",
    "replacement",
    "housing",
    "available",
    "savings",
    "allowance",
    "supplement",
    "child_cost",
    "maintenance",
)
PAIRED = {"matches", "marriages", "separations", "divorces", "attempts", "moves", "purchases"}


# @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
WOMEN = (
    "Maja Liv Sanna Nora Alva Linn Vera Moa Emma Saga Klara Elsa Alma Frida Ida Ebba Sara Tina "
    "Freja Elin Malin Hanna Ellen Astrid Karin"
).split()
MEN = (
    "Olle Isak Erik Adam Jens Lars Sam Nils Emil Noah Leo Max Hugo Anton Aron Tage Filip Elias "
    "Ivar Oscar Carl Joel Viktor Axel Bo"
).split()
SURNAMES = (
    "Lind Berg Ström Ali Söder Ek Dahl Wall Nordin Falk Karlsson Nguyen Jansson Ahl Lindgren "
    "Lund Holm Sjöberg Nilsson Bergman Persson Öberg Rosén Hansson"
).split()


def display_name(pid: int, female: bool, seed: int) -> str:
    # @spec SPEC-042#REQ-002 @adr ADR-017#DEC-002
    given = WOMEN if female else MEN
    return (
        given[(pid * 13 + seed) % len(given)]
        + " "
        + SURNAMES[(pid * 17 + pid // 19) % len(SURNAMES)]
    )


def snapshot(p: Person) -> list[Any]:
    # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
    return [round(v) if isinstance(v, float) else v for v in (getattr(p, k) for k in FIELDS)]


def person_label(p: Person, w: World, book: NameBook | None) -> tuple[str, str]:
    # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
    if book is None:
        return display_name(p.id, p.female, w.cfg.seed), ""
    year = w.cfg.start + max(0, w.index - 1) // w.cfg.ticks
    identity = book.enter(
        p.id, p.female, p.cohort, year, p.mother, p.father, immigrant=bool(w.index and not p.mother)
    )
    source = identity.tradition
    if identity.reference:
        source += f" {identity.reference}"
        if identity.reference != p.cohort:
            source += " (lånat år)"
    return identity.full, source


def event_rows(
    e: dict[str, Any], residents: Container[int], book: NameBook | None = None
) -> Iterator[tuple[int, int, str, int, str]]:
    # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
    pid, t, kind = e["person"], e["tick"], e["event"]
    peer = e.get("partner", 0)
    if kind == "separations" and e.get("married"):
        kind = "divorces"
    detail = e.get("route") or e.get("zone") or ("blended" if e.get("blended") else "")
    yield pid, t, kind, peer, detail
    if kind in PAIRED and peer:
        yield peer, t, kind, pid, detail
    # @spec SPEC-043#REQ-002 @adr ADR-018#DEC-002
    if kind == "marriages" and book:
        change = book.marry(pid, peer, t)
        if change:
            yield change[0], t, "name_change", 0, change[1]
    if kind in {"deaths", "emigrants"} and peer:
        yield peer, t, "partner_" + kind, pid, ""
    if kind == "born":
        for parent in (e["mother"], e["father"]):
            if parent in residents:
                yield parent, t, "child", pid, detail


class Archive:
    def __init__(self, stride: int, book: NameBook | None = None):
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        if type(stride) is not int or stride < 1:
            raise ValueError("stride must be a positive integer")
        self.stride = stride
        self.book = book
        self.people: dict[int, dict[str, Any]] = {}
        self.data: dict[str, Any] = {"frames": [], "people": self.people, "fields": FIELDS}

    def enter(self, p: Person, w: World) -> None:
        # @spec SPEC-043#REQ-001 @adr ADR-018#DEC-001
        name, source = person_label(p, w, self.book)
        self.people[p.id] = dict(
            mother=p.mother,
            father=p.father,
            born=p.born,
            cohort=p.cohort,
            female=p.female,
            entered=w.index,
            # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
            warmup=p.warmup,
            exit=None,
            name=name,
            source=source,
            events=[],
        )

    def observe(self, w: World) -> None:
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        if w.index == 0:
            self.data["scenario"] = asdict(w.cfg)
            self.data["naming"] = self.book.options if self.book else None
            for person in w.people.values():
                self.enter(person, w)
        for event in w.log:
            if event["event"] in ("born", "immigrants"):
                self.enter(w.people[cast(int, event["person"])], w)
            # @spec SPEC-042#REQ-001 @adr ADR-017#DEC-001
            for pid, t, kind, peer, detail in event_rows(event, w.people, self.book):
                self.people[pid]["events"].append([t, kind, peer, detail])
                if kind in {"deaths", "emigrants"}:
                    self.people[pid]["exit"] = t
        # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
        if w.index % self.stride and not w.finished and not w.boundary:
            return
        states = {p.id: snapshot(p) for p in w.people.values()}
        frame = dict(tick=w.index, states=states)
        if w.burn:
            self.data["warmup"] = w.burn.report()
            frame["remaining"] = w.burn.remaining
        self.data["frames"].append(frame)


def render(data: dict[str, Any], template: str) -> str:
    # @spec SPEC-041#REQ-002 @adr ADR-016#DEC-003
    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
    if "__PYRAMIDS__" in template:
        from .pyramid import references

        template = template.replace("__PYRAMIDS__", json.dumps(references(), separators=(",", ":")))
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    return template.replace("__ARCHIVE__", payload.replace("<", "\\u003c"))
