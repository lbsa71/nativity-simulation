"""Persistent differences in monthly natural conception probability."""

from functools import lru_cache
from math import expm1, log1p
from random import Random

from .flow_graph import Signals, validate


def check(settings: Signals) -> None:
    # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
    validate(settings, {"individual", "extra_individual", "pair"}, 0, 0.5)
    if sum(settings.values()) > 0.5:
        raise ValueError("Total fecundability weights exceed 0.5")


@lru_cache(maxsize=32768)
def signs(seed: int, first: int, second: int = 0) -> tuple[int, int]:
    # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
    bits = Random(f"fecundability/{seed}/{first}/{second}").getrandbits(2)
    return (1 if bits & 1 else -1, 1 if bits & 2 else -1)


def score(seed: int, one: int, two: int, settings: Signals) -> float:
    # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
    a, b = signs(seed, one)
    c, d = signs(seed, two)
    pair = settings.get("pair", 0.0)
    return (
        settings.get("individual", 0.0) * (a + c)
        + settings.get("extra_individual", 0.0) * (b + d)
        + (pair * sum(signs(seed, min(one, two), max(one, two))) if pair else 0.0)
    )


def adjusted(annual: float, effect: float) -> float:
    # @spec SPEC-067#REQ-001 @adr ADR-041#DEC-001
    if not effect or annual in (0.0, 1.0):
        return annual
    p = -expm1(log1p(-annual) / 12)
    return -expm1(12 * log1p(-(p + p * (1 - p) * effect)))
