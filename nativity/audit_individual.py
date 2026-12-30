"""Score archived individual paths separately from the national cohort model."""

import csv
from math import sqrt
from pathlib import Path
from statistics import fmean, stdev

from .backtest import Row, source
from .chance_panel import hfd
from .historical_bridge import DOCS
from .history import N


def compare(rows: list[Row], reference: Row, opening: int) -> list[Row]:
    # @spec SPEC-074#REQ-005 @adr ADR-048#DEC-005
    if (
        sorted(int(r["seed"]) for r in rows) != list(range(401, 417))
        or len({(r["mode"], r["year"]) for r in rows}) != 1
    ):
        raise ValueError("Incomplete individual comparison")
    if any(int(r["born"]) != int(r["first"]) + int(r["siblings"]) for r in rows):
        raise ValueError("Birth order mismatch")
    mode = rows[0]["mode"]
    if mode not in ("free", "given"):
        raise ValueError("Unexpected migration mode")
    result = []
    for metric, total in reference.items():
        values = [float(r[metric]) for r in rows]
        actual = total * N / opening
        estimate = fmean(values)
        given = mode == "given" and metric in ("immigrants", "emigrants")
        result.append(
            dict(
                mode=mode,
                year=rows[0]["year"],
                metric=metric,
                role="input" if given else "forecast",
                simulated=estimate,
                observed=actual,
                error=None if given else estimate - actual,
                mc_se=stdev(values) / sqrt(len(values)),
            )
        )
    return result


def individual(path: Path) -> list[Row]:
    # @spec SPEC-074#REQ-005 @adr ADR-048#DEC-005
    counts, _ = hfd(path)
    scb = source()
    with (DOCS / "test50.csv").open(encoding="utf-8") as file:
        archive = list(csv.DictReader(file))
    result = []
    for year in range(2016, 2024):
        n, b, d, i, e = scb[year]
        if abs(sum(counts[year].values()) - b) > 0.1:
            raise ValueError("Inconsistent source totals")
        first = sum(x for (_, k), x in counts[year].items() if k == 1)
        ref = dict(
            population=n,
            born=b,
            deaths=d,
            first=first,
            siblings=b - first,
            immigrants=i,
            emigrants=e,
        )
        for mode in ("free", "given"):
            rows: list[Row] = [r for r in archive if r["mode"] == mode and int(r["year"]) == year]
            result.extend(compare(rows, ref, scb[2011][0]))
    return result
