"""Calendar windows for synthetic disturbances, separate from fitted rates."""

from math import expm1, isfinite, log1p
from typing import Any

# @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
type Shock = dict[str, Any]
RISKS = ("die", "emigrate", "immigrate", "attempt")


def check(shocks: list[Shock], ticks: int) -> None:
    # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
    if not isinstance(shocks, list):
        raise ValueError("shocks must be a list")
    for s in shocks:
        if not isinstance(s, dict) or s.keys() - {
            "name",
            "start",
            "end",
            "sex",
            "min_age",
            "max_age",
            *RISKS,
        }:
            raise ValueError("invalid shock")
        if not isinstance(s.get("name"), str) or not s["name"].strip() or not s.keys() & set(RISKS):
            raise ValueError("name and at least one hazard required")
        for key in ("start", "end", "min_age", "max_age", *RISKS):
            v = s.get(key, 0)
            if type(v) not in (int, float) or not isfinite(v) or v < 0 or v > 10000:
                raise ValueError("invalid shock value")
        if (
            not {"start", "end"} <= s.keys()
            or s["start"] >= s["end"]
            or any(abs(s[k] * ticks - round(s[k] * ticks)) > 1e-8 for k in ("start", "end"))
        ):
            raise ValueError("align positive shock intervals to ticks")
        if s.get("sex", "F") not in ("M", "F") or s.get("min_age", 0) >= s.get("max_age", 200):
            raise ValueError("invalid sex or age bounds")
        if "immigrate" in s and s.keys() & {"min_age", "max_age", "sex"}:
            raise ValueError("immigration is a population-wide flow")


def exposure(shocks: list[Shock], now: float, age: float, female: bool) -> dict[str, float]:
    # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
    factors: dict[str, float] = {}
    for s in shocks:
        if not s["start"] <= now < s["end"] or not s.get("min_age", 0) <= age < s.get(
            "max_age", 200
        ):
            continue
        if "sex" in s and (s["sex"] == "F") != female:
            continue
        for key in RISKS:
            if key in s:
                factors[key] = factors.get(key, 1.0) * s[key]
    return factors


def adjust(probability: float, factor: float) -> float:
    # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
    if not factor or not probability:
        return 0.0
    if factor == 1 or probability == 1:
        return probability
    return -expm1(factor * log1p(-probability))
