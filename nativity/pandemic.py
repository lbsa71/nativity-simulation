"""One-year shifts in sibling spacing within previous-birth cohorts."""

from dataclasses import dataclass, replace

from .cohort_path import Vector
from .sibling_risk import AGES, Schedule, weights


@dataclass(frozen=True)
class Move:
    # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
    share: float = 0.15
    peak: int = 2021
    include_early: bool = True
    include_peak: bool = True
    thirds: bool = False
    pulse: bool = False


def transfer(p: float, q: float, share: float) -> tuple[float, float]:
    # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
    if not all(0 <= x <= 1 for x in (p, q, share)):
        raise ValueError("Invalid transfer probability")
    left = 1 - share * q
    return p + (1 - p) * share * q, q * (1 - share) / left if left else 0.0


def shift(base: Schedule, plan: Schedule, year: int, move: Move) -> Schedule:
    # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
    if base.rule != "conditional" or plan.rule != "conditional":
        raise ValueError("Conditional risk required")
    timing: dict[tuple[int, int], Vector] = {}
    for onset, s in (
        (move.peak - 1, move.share / 12 if move.include_early else 0),
        (move.peak, move.share if move.include_peak else 0),
    ):
        follow = year - onset
        if not s or follow not in (0, 1) or (follow and move.pulse):
            continue
        # @spec SPEC-076#REQ-001 @adr ADR-050#DEC-001
        for a in AGES[:-1]:
            for k in (1, 2) if move.thirds else (1,):
                w = weights(k, True)
                rates = [base.rates[min(45, max(19, a + i)), k] for i in (0, 1)]
                if min(rates) <= 0:
                    continue
                moved = transfer(rates[0] * w[1], rates[1] * w[2], s)
                timing.setdefault((a + follow, k), w)[1 + follow] = moved[follow] / rates[follow]
    return replace(plan, spacing=timing or None)
