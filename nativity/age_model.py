"""Optional age mechanisms. ESS anchors are judgments, not biological cutoffs."""

from math import exp

from .flow_graph import Signals, bounded, validate

# @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
DEFAULTS: Signals = dict(
    timing=1, partner=1, biology=1, urgency=1, retirement=-1, freeze=0, extra=0
)


def options(raw: Signals, clock: str) -> Signals:
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    validate(raw, set(DEFAULTS), -1, 4)
    cfg = DEFAULTS | raw
    if (
        clock != "continuous"
        or abs(cfg["retirement"]) > 1
        or cfg["extra"] < 0
        or any(cfg[k] not in (0, 1) for k in ("timing", "partner", "biology", "urgency", "freeze"))
    ):
        raise ValueError("Invalid age settings or non-continuous clock")
    return cfg


def projected(age: float) -> tuple[float, ...]:
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    return tuple(age + 0.75 + k for k in (13, 16, 19, 25))


def father_age(cfg: Signals, mother: float, father: float) -> float:
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    return father if cfg["partner"] else mother


def timing(cfg: Signals, year: float, age: float, female: bool, shift: float) -> tuple[float, bool]:
    """Signed change in readiness and voluntary end of planned attempts."""
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    if not cfg["timing"]:
        return 0.0, False
    t = bounded(((2012 if cfg["freeze"] else year) - 2006.5) / 12)
    ideal, deadline = (
        (25.7 + 1.1 * t, 42.5 + 1.6 * t) if female else (27.1 + 1.2 * t, 47.8 + 1.2 * t)
    )
    ideal += shift + cfg["extra"] * bounded((year - 2016) / 8)
    age_at_birth = age + 0.75
    left = deadline + shift - age_at_birth
    wait = 0.36 * bounded((ideal - age_at_birth) / 5)
    rush = 0.12 * cfg["urgency"] * bounded((8 - left) / 5) * bounded(left / 2)
    late = 0.45 * bounded((2 - left) / 4)
    retired = sum(bounded((a - 65) / 4) for a in projected(age)) / 4
    return rush - wait - late + 0.20 * cfg["retirement"] * retired, left <= -2


def biological_age(cfg: Signals, age: float, male_age: float) -> float:
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    if not cfg["biology"]:
        return exp(-(((min(age, 27) - 27) / 13) ** 2))
    male = 1 - 0.20 * bounded((male_age - 32) / 20)
    return exp(-(((age - 27) / 13) ** 2)) * male


def risk(age: float) -> float:
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    # Scenario interpolation of recognized pregnancy loss, not Swedish estimates.
    points = ((18, 0.16), (22, 0.12), (27, 0.10), (32, 0.11), (37, 0.17), (42, 0.32), (46, 0.53))
    for (a, x), (b, y) in zip(points, points[1:], strict=False):
        if age <= b:
            return x + (y - x) * bounded((age - a) / (b - a))
    return points[-1][1]
