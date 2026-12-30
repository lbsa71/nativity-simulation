"""Retrospective timing audit after forecasts have been frozen."""

from collections import Counter

from .backtest import Row
from .turning_signals import RULES


def turns(series: dict[int, float], width: int) -> dict[int, str]:
    # @spec SPEC-070#REQ-006 @adr ADR-044#DEC-006
    if width not in (1, 3):
        raise ValueError("Invalid width")
    v = series
    if width == 3:
        v = {
            y: (series[y - 1] + x + series[y + 1]) / 3
            for y, x in series.items()
            if y - 1 in series and y + 1 in series
        }
    result = {}
    for y, x in v.items():
        if y - 1 not in v or y + 1 not in v:
            continue
        if x > max(v[y - 1], v[y + 1]):
            result[y] = "peak"
        elif x < min(v[y - 1], v[y + 1]):
            result[y] = "low"
    return result


def match(actual: list[int], predicted: list[int]) -> list[tuple[int | None, int | None]]:
    # @spec SPEC-070#REQ-006 @adr ADR-044#DEC-006
    exact = set(actual) & set(predicted)
    available = set(predicted) - exact
    result: list[tuple[int | None, int | None]] = []
    for y in sorted(actual):
        guess = y if y in exact else next((d for d in (y - 1, y + 1) if d in available), None)
        if guess is not None:
            available.discard(guess)
        result.append((y, guess))
    return result + [(None, y) for y in sorted(available)]


def audit(rows: list[Row]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-070#REQ-006 @adr ADR-044#DEC-006
    details: list[Row] = []
    summary: list[Row] = []
    for rule in RULES:
        points = [r for r in rows if r["model"] == rule and r["metric"] == "born"]
        tight = sum(r["error"] <= 4.9 for r in points)
        for width in (1, 3):
            actual = turns({r["year"]: r["actual"] for r in points}, width)
            pred = turns({r["year"]: r["prediction"] for r in points}, width)
            counts = Counter[str]()
            for kind in ("peak", "low"):
                pairs = match(
                    [y for y, k in actual.items() if k == kind],
                    [y for y, k in pred.items() if k == kind],
                )
                for a, p in pairs:
                    if a is None:
                        status = "extra"
                    elif p is None:
                        status = "miss"
                    else:
                        status = {-1: "early", 0: "exact", 1: "late"}[p - a]
                    counts[status] += 1
                    details.append(
                        dict(
                            model=rule,
                            width=width,
                            kind=kind,
                            observed=a,
                            prediction=p,
                            status=status,
                        )
                    )
            if sum(counts.values()) - counts["extra"] != len(actual) or sum(
                counts.values()
            ) - counts["miss"] != len(pred):
                raise ValueError("Unreconciled turns")
            summary.append(
                dict(
                    model=rule,
                    width=width,
                    observed=len(actual),
                    predicted=len(pred),
                    exact=counts["exact"],
                    early=counts["early"],
                    late=counts["late"],
                    miss=counts["miss"],
                    extra=counts["extra"],
                    annual_birth_hits_4_9=tight,
                )
            )
    return details, summary
