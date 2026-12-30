"""Matched contrasts on realized paths, including downstream siblings."""

from itertools import combinations
from math import sqrt
from statistics import fmean, stdev

from .backtest import Row
from .cohort_path import Vector

# @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
CHANNELS = "PEHD"
EXTRA = ("additive", "overall", "housing", "translate", "faster", "trend")


def factorial() -> list[str]:
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    return ["".join(c) or "base" for n in range(5) for c in combinations(CHANNELS, n)]


def contrasts(values: dict[str, float]) -> dict[str, float]:
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    base = values["base"]
    result = {"joint": values[CHANNELS] - base}
    result["extra"] = result["joint"] - sum(values[k] - base for k in CHANNELS)
    for k in CHANNELS:
        result["alone_" + k] = values[k] - base
        result["add_" + k + "_last"] = values[CHANNELS] - values[CHANNELS.replace(k, "")]
    for a, b in combinations(CHANNELS, 2):
        result["pair_" + a + b] = values[a + b] - values[a] - values[b] + base
    return result


def effects(paths: dict[str, dict[str, Vector]]) -> list[Row]:
    # @spec SPEC-073#REQ-003 @adr ADR-047#DEC-003
    rows = []
    for metric in ("first", "second", "siblings", "born"):
        names = factorial()
        samples = [
            contrasts(dict(zip(names, values, strict=True)))
            for values in zip(*(paths[n][metric] for n in names), strict=True)
        ]
        for term in samples[0]:
            dist = [s[term] for s in samples]
            rows.append(
                dict(
                    metric=metric,
                    term=term,
                    change=fmean(dist),
                    mc_se=stdev(dist) / sqrt(len(dist)),
                    runs=len(dist),
                )
            )
    return rows
