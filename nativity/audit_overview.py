"""Check the frozen panels before summarizing errors."""

from collections import defaultdict
from math import isfinite
from statistics import fmean

from .backtest import Row
from .chance_score import YEARS

# @spec SPEC-074#REQ-002 @adr ADR-048#DEC-002
FLOWS = ("born", "first", "second", "third", "later", "deaths")
METRICS = (*FLOWS, "population", "tv", *(f"p_{i}" for i in range(5)))


def summarize(key: str, rows: list[Row]) -> Row:
    # @spec SPEC-074#REQ-002 @adr ADR-048#DEC-002
    rows = sorted(rows, key=lambda r: int(r["year"]))
    if key not in METRICS or [int(r["year"]) for r in rows] != list(YEARS):
        raise ValueError("Invalid metric or annual panel")
    errors = []
    misses = []
    for r in rows:
        obs, mean, low, high = [float(r[k]) for k in ("observed", "mean", "low", "high")]
        if (
            not all(map(isfinite, (obs, mean, low, high)))
            or high < low
            or int(r["inside"]) != int(low <= obs <= high)
        ):
            raise ValueError("Invalid annual interval")
        if not low <= obs <= high:
            misses.append(int(r["year"]))
        errors.append(mean - obs)
    peak = max(range(len(errors)), key=lambda i: abs(errors[i]))
    # @spec SPEC-074#REQ-002 @adr ADR-048#DEC-002
    return dict(
        metric=key,
        unit="pp" if key == "tv" or key.startswith("p_") else "people",
        net=sum(errors) if key in FLOWS else None,
        bias=fmean(errors),
        mae=fmean(map(abs, errors)),
        worst_year=YEARS[peak],
        worst_error=errors[peak],
        last_error=errors[-1],
        covered=len(YEARS) - len(misses),
        first_miss=misses[0] if misses else None,
    )


def overview(rows: list[Row]) -> list[Row]:
    # @spec SPEC-074#REQ-002 @adr ADR-048#DEC-002
    groups: dict[tuple[str, str], list[Row]] = defaultdict(list)
    refs: dict[tuple[str, int], float] = {}
    for r in rows:
        key = r["metric"]
        if key == "timing" and r["year"] == "all":
            continue
        value = float(r["observed"])
        # The pyramid distance uses each scenario's own center.
        if key != "tv" and refs.setdefault((key, int(r["year"])), value) != value:
            raise ValueError("Swedish outcomes differ across scenarios")
        groups[r["model"], key].append(r)
    return [dict(model=m, **summarize(k, v)) for (m, k), v in groups.items()]
