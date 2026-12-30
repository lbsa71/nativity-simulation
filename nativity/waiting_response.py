"""Time actually spent trying in the current partnership."""

from dataclasses import dataclass
from math import inf

from .disturbance import adjust
from .flow_graph import Signals, validate


def check(settings: Signals) -> None:
    # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
    validate(settings, {"pause", "split"}, 0, 4)
    if settings.get("pause", 0) > 1:
        raise ValueError("Invalid pause probability")


@dataclass(slots=True)
class Waiting:
    # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
    elapsed: float = 0.0
    pause_until: float = -inf
    response_until: float = -inf
    restarting: bool = False

    def add(self, start: float, end: float) -> None:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        self.elapsed += max(0.0, end - start)

    def due(self) -> bool:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        return self.elapsed >= 1 - 1e-10

    def review(self, now: float, chance: float, draw: float) -> bool:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        if not self.due():
            raise ValueError("Incomplete year")
        self.elapsed = max(0.0, self.elapsed - 1)
        self.response_until = now + 1
        if draw < chance:
            self.pause_until = now + 0.5
            self.restarting = True
            return True
        return False

    def paused(self, now: float) -> bool:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        return now + 1e-10 < self.pause_until

    def risk(self, probability: float, now: float, factor: float) -> float:
        # @spec SPEC-068#REQ-001 @adr ADR-042#DEC-001
        return adjust(probability, factor) if now < self.response_until else probability
