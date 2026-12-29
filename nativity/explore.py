"""Read-only, compact snapshots and a per-person event index for local replay."""

import json
from dataclasses import asdict
from typing import Any, cast

from .flow_events import World
from .flow_people import Person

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


class Archive:
    def __init__(self, stride: int):
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        if type(stride) is not int or stride < 1:
            raise ValueError("stride must be a positive integer")
        self.stride = stride
        self.people: dict[int, dict[str, Any]] = {}
        self.data: dict[str, Any] = {"frames": [], "people": self.people, "fields": FIELDS}

    def enter(self, p: Person, tick: int) -> None:
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        self.people[p.id] = dict(
            mother=p.mother,
            father=p.father,
            born=p.born,
            cohort=p.cohort,
            female=p.female,
            entered=tick,
            exit=None,
            events=[],
        )

    def index_event(self, e: dict[str, Any]) -> None:
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        pid, t, kind = e["person"], e["tick"], e["event"]
        who = self.people[pid]
        peer = e.get("partner", 0)
        if kind == "separations" and e.get("married"):
            kind = "divorces"
        detail = e.get("route") or e.get("zone") or ("blended" if e.get("blended") else "")
        who["events"].append([t, kind, peer, detail])
        if kind in PAIRED and peer:
            self.people[peer]["events"].append([t, kind, pid, detail])
        if kind in {"deaths", "emigrants"}:
            who["exit"] = t
            if peer:
                self.people[peer]["events"].append([t, "partner_" + kind, pid, ""])
        if kind == "born":
            for parent in (who["mother"], who["father"]):
                if parent and self.people[parent]["exit"] is None:
                    self.people[parent]["events"].append([t, "child", pid, detail])

    def observe(self, w: World) -> None:
        # @spec SPEC-041#REQ-001 @adr ADR-016#DEC-003
        if w.index == 0:
            self.data["scenario"] = asdict(w.cfg)
            for person in w.people.values():
                self.enter(person, 0)
        for event in w.log:
            if event["event"] in ("born", "immigrants"):
                self.enter(w.people[cast(int, event["person"])], w.index)
            self.index_event(event)
        if w.index % self.stride and w.index != w.cfg.years * w.cfg.ticks:
            return
        states = {
            p.id: [
                round(getattr(p, k)) if isinstance(getattr(p, k), float) else getattr(p, k)
                for k in FIELDS
            ]
            for p in w.people.values()
        }
        self.data["frames"].append(dict(tick=w.index, states=states))


def render(data: dict[str, Any], template: str) -> str:
    # @spec SPEC-041#REQ-002 @adr ADR-016#DEC-003
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    return template.replace("__ARCHIVE__", payload.replace("<", "\\u003c"))
