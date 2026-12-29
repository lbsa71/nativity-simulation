"""Separate disappearance of initial residents from complete mortality follow-up."""

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class Warmup:
    # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
    mode: str
    remaining: int
    status: str = "waiting"
    deaths: int = 0
    emigrated: int = 0
    study_tick: int | None = None

    def depart(self, kind: str) -> None:
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        if kind == "deaths":
            self.deaths += 1
        elif kind == "emigrants":
            self.emigrated += 1
        else:
            return
        self.remaining -= 1

    def advance(self, tick: int, limit: int, population: int) -> None:
        # @spec SPEC-054#REQ-001 @adr ADR-028#DEC-001
        if self.status != "waiting":
            return
        if not population:
            self.status = "extinct"
        elif not self.remaining:
            if self.mode == "deaths" and self.emigrated:
                self.status = "unverified"
            else:
                self.status = "ready"
                self.study_tick = tick
        elif tick >= limit:
            self.status = "limit"

    def report(self) -> dict[str, Any]:
        # @spec SPEC-054#REQ-002 @adr ADR-028#DEC-002
        return asdict(self)
