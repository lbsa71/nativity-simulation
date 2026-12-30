"""Opportunity time on the original path, independent of later outcomes."""

from dataclasses import dataclass


@dataclass
class Opportunity:
    # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
    mother: int
    start: float
    end: float
    partner: int
    open_plans: bool
    closed: bool
    a: float
    b: float
    delay: float

    def duration(self, birth: float) -> float:
        # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
        return max(0.0, min(self.end, birth + 3) - max(self.start, birth + 0.5))

    def reason(self) -> str:
        # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
        if not self.open_plans:
            return "plan"
        if self.closed:
            return "age"
        if self.a < 0.36:
            return "both" if self.b < 0.36 else "mother"
        return "partner" if self.b < 0.36 else "waiting"

    def faster(self, birth: float) -> bool:
        # @spec SPEC-066#REQ-001 @adr ADR-040#DEC-001
        return self.reason() == "waiting" and self.delay / 2 < self.duration(birth)
