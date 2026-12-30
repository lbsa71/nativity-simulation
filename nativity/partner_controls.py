"""Enumerate profile combinations with equal time trying before and after a switch."""

from collections import Counter
from itertools import product
from math import expm1, log1p

from .age_model import DEFAULTS, biological_age, risk
from .fecundability import adjusted
from .fecundity_panel import SETTINGS
from .flow_people import ANNUAL, EVENT


def effects(first: float, second: float) -> dict[float, float]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    masses: Counter[float] = Counter()
    for x, y in product((-1, 1), repeat=2):
        masses[first * x + second * y] += 1
    return {value: n / 4 for value, n in masses.items()}


def experiment(rule: str, history: str) -> dict[str, float]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    config = SETTINGS[rule]
    people = effects(config.get("individual", 0.0), config.get("extra_individual", 0.0))
    pair = config.get("pair", 0.0)
    pairs = effects(pair, pair)
    annual = ANNUAL["conceive"] * biological_age(DEFAULTS, 30, 32)
    live = 1 - risk(30) * EVENT["loss"] / 0.14 - EVENT["termination"]
    if history not in ("all", "failed", "one", "two"):
        raise ValueError("Invalid history")

    def chance(a: float, b: float, c: float, months: int) -> float:
        # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
        return -expm1(log1p(-adjusted(annual, a + b + c)) * months / 12)

    months = (1, 6, 12, 15, 24)
    fresh = {
        (a, m): sum(p * q * chance(a, b, c, m) for b, p in people.items() for c, q in pairs.items())
        for a in people
        for m in months
    }
    totals: dict[str, float] = {"mass": 0.0}
    for a, b, c in product(people, people, pairs):
        previous = chance(a, b, c, 12)
        weight = (
            people[a]
            * people[b]
            * pairs[c]
            * {
                "all": 1.0,
                "failed": 1 - previous,
                "one": live * previous,
                "two": (live * previous) ** 2,
            }[history]
        )
        totals["mass"] += weight
        for m in months:
            for label, p in (
                ("same", chance(a, b, c, m)),
                ("new", fresh[a, m]),
                ("both", fresh[a, m] * fresh[b, m]),
            ):
                key = label + str(m) if m != 15 else label + "_birth24"
                if m == 15:
                    p *= live ** (2 if label == "both" else 1)
                totals[key] = totals.get(key, 0.0) + weight * p
    return {k: v / totals["mass"] if k != "mass" else v for k, v in totals.items()}
