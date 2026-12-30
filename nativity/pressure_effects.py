"""Matched annual and period contrasts over the full cost factorial."""

from itertools import combinations
from math import sqrt
from statistics import fmean, stdev

from .backtest import Row
from .cohort_path import Vector

# @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
CHANNELS = "RIHM"
type Draws = dict[tuple[str, str], Vector]


def factorial() -> list[str]:
    # @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
    return ["".join(c) or "base" for n in range(5) for c in combinations(CHANNELS, n)]


def contrasts(values: dict[str, float]) -> dict[str, float]:
    # @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
    base = values["base"]
    result = {f"alone_{k}": values[k] - base for k in CHANNELS}
    joint = values[CHANNELS] - base
    result.update(extra=joint - sum(result.values()), joint=joint)
    for k in CHANNELS:
        result["last_" + k] = values[CHANNELS] - values[CHANNELS.replace(k, "")]
    for a, b in combinations(CHANNELS, 2):
        result["pair_" + a + b] = values[a + b] - values[a] - values[b] + base
    return result


def effects(paths: dict[str, Draws]) -> list[Row]:
    # @spec SPEC-075#REQ-004 @adr ADR-049#DEC-004
    rows = []
    arms = factorial()
    for key in paths["base"]:
        matched = [
            contrasts(dict(zip(arms, draw, strict=True)))
            for draw in zip(*(paths[name][key] for name in arms), strict=True)
        ]
        for term in matched[0]:
            dist = [r[term] for r in matched]
            rows.append(
                dict(
                    metric=key[0],
                    period=key[1],
                    term=term,
                    change=fmean(dist),
                    mc_se=stdev(dist) / sqrt(len(dist)),
                    runs=len(dist),
                )
            )
    return rows
