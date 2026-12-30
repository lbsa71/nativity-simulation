"""Practical hit rates and separate empirical one-step prediction bands."""

from collections import defaultdict
from math import ceil
from statistics import mean

from .backtest import Row

# @spec SPEC-069#REQ-003 @adr ADR-043#DEC-003
MARGINS = {"population": 1, "born": 5, "deaths": 10, "immigrants": 15, "emigrants": 15, "tv": 1}


def interval(prediction: float, past: list[float]) -> tuple[float, float] | None:
    # @spec SPEC-069#REQ-003 @adr ADR-043#DEC-003
    window = sorted(past[-40:])
    if len(window) < 19:
        return None
    q = window[ceil(0.95 * (len(window) + 1)) - 1]
    return max(0.0, prediction - prediction * q), prediction + prediction * q


def scores(rows: list[Row]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-069#REQ-003 @adr ADR-043#DEC-003
    history: dict[tuple[str, str], list[float]] = defaultdict(list)
    result: list[Row] = []
    summary = []
    groups: dict[tuple[str, str, str], list[Row]] = defaultdict(list)
    seen = set()
    for row in sorted(rows, key=lambda r: r["year"]):
        y, model = row["year"], row["model"]
        if (y, model) in seen:
            raise ValueError("Duplicate year")
        seen.add((y, model))
        hits = []
        for metric, guess in row["predicted"].items():
            actual = row["actual"][metric]
            error = abs(guess - actual)
            percent = error * 100 / actual if metric != "tv" else error
            prior = history[model, metric]
            bounds = None
            if row["one_step"] and metric != "tv":
                bounds = interval(guess, prior)
                prior.append(error / guess)
            hit = int(percent <= MARGINS[metric])
            hits.append(hit)
            item = dict(
                year=y,
                model=model,
                metric=metric,
                actual=actual,
                prediction=guess,
                error=percent,
                within=hit,
                low=bounds[0] if bounds else None,
                high=bounds[1] if bounds else None,
            )
            result.append(item)
            groups[model, metric, "all"].append(item)
            if 2016 <= y <= 2024:
                groups[model, metric, "recent"].append(item)
        if set(row["predicted"]) == {"population", "born", "deaths", "tv"}:
            groups[model, "joint", "all"].append(dict(year=y, within=min(hits), low=None))
            if 2016 <= y <= 2024:
                groups[model, "joint", "recent"].append(dict(year=y, within=min(hits), low=None))
    for (model, metric, period), sample in groups.items():
        covered = [r for r in sample if r["low"] is not None]
        hits_n = sum(r["within"] for r in sample)
        summary.append(
            dict(
                model=model,
                metric=metric,
                period=period,
                first=sample[0]["year"],
                last=sample[-1]["year"],
                n=len(sample),
                hits=hits_n,
                pct=100 * hits_n / len(sample),
                goal=int(hits_n >= ceil(0.95 * len(sample))),
                mean_error=mean(r["error"] for r in sample) if metric != "joint" else None,
                intervals=len(covered),
                covered=sum(r["low"] <= r["actual"] <= r["high"] for r in covered)
                if covered
                else None,
                width_pct=mean(100 * (r["high"] - r["low"]) / r["prediction"] for r in covered)
                if covered
                else None,
            )
        )
    return result, summary
