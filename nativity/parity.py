"""Birth order is counted per live baby, decisions per previous maternal parity."""

from math import expm1, log1p
from statistics import mean

# @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
ORDERS = ("b1", "b2", "b3", "b4plus")


def bucket(prior: int) -> int:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    return min(prior, 3)


def hazard(prob: float, factors: list[float] | None, prior: int) -> float:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    if not factors or factors[bucket(prior)] == 1 or prob in (0, 1):
        return prob
    return -expm1(log1p(-prob) * factors[bucket(prior)])


def source_order(prior: int, children: int, previous: bool) -> list[tuple[int, str]]:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    source = "simulated" if previous else "opening"
    if not prior:
        return [(0, "first")] + [(1, "multiple")] * (children - 1)
    return [(bucket(prior + i), source) for i in range(children)]


def update(factors: list[float], target: list[float], simulated: list[float]) -> list[float]:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    return [
        min(6.0, max(0.15, f * (t / v) ** 0.8)) if v else 6.0
        for f, t, v in zip(factors, target, simulated, strict=True)
    ]


def loss(target: list[float], simulated: list[float]) -> float:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    return mean(((v - t) / (0.1 * t)) ** 2 for t, v in zip(target, simulated, strict=True))
