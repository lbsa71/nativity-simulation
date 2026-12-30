"""Frozen mortality improvement from two pre-control five-year periods."""

from .cohort_path import Frame, Vector, exposed, learn
from .dated_changes import pulse


def slope(early: Vector, late: Vector, exposure: Vector) -> float:
    # @spec SPEC-072#REQ-002 @adr ADR-046#DEC-002
    before = sum(x * w for x, w in zip(early, exposure, strict=True))
    after = sum(x * w for x, w in zip(late, exposure, strict=True))
    if min(before, after) <= 0:
        raise ValueError("Missing mortality")
    return float((after / before) ** 0.1)


def fit(data: dict[int, Frame]) -> tuple[Vector, Vector]:
    # @spec SPEC-072#REQ-002 @adr ADR-046#DEC-002
    early, late = learn(data, 2006)[1], learn(data, 2016)[1]
    pools = [exposed(data[y - 1].residents, data[y].born[:2], data[y]) for y in range(2011, 2016)]
    exposure = [sum(row) for row in zip(*pools, strict=True)]
    annual = [0.0] * 192
    cuts = [0, 1, *range(5, 96, 5), 96]
    for start, stop in zip(cuts[:-1], cuts[1:], strict=True):
        for sex in (0, 1):
            segment = slice(2 * start + sex, 2 * stop, 2)
            factor = slope(early[segment], late[segment], exposure[segment])
            annual[segment] = [factor] * (stop - start)
    return late, annual


def project(rate: float, factor: float, year: int, mode: str) -> float:
    # @spec SPEC-072#REQ-002 @adr ADR-046#DEC-002
    if mode not in ("level", "trend", "crisis", "placebo"):
        raise ValueError(mode)
    trend = 1.0 if mode == "level" else factor ** (year - 2013)
    shock = pulse(year + 2) if mode == "placebo" else pulse(year) if mode == "crisis" else 1.0
    q = rate * trend * shock
    if not 0 <= q <= 1:
        raise ValueError("Impossible mortality")
    return q
