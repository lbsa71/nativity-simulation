"""Practical limits on yearly and accumulated errors, distinct from null tests."""

from .backtest import Row
from .chance_score import YEARS, Sample, Series, mean_path
from .cohort_path import Vector, distance

# @spec SPEC-071#REQ-005 @adr ADR-045#DEC-005
LIMITS = {"annual_pct": 2.0, "net_pct": 1.0, "gross_pct": 1.5}


def running(pred: Vector, obs: Vector) -> list[Row]:
    # @spec SPEC-071#REQ-005 @adr ADR-045#DEC-005
    rows = []
    actual = expected = gross = 0.0
    for p, x in zip(pred, obs, strict=True):
        expected += p
        actual += x
        gross += abs(p - x)
        rows.append(
            dict(
                pred=p,
                actual=x,
                annual_pct=100 * abs(p - x) / x,
                cum_pred=expected,
                cum_actual=actual,
                net=expected - actual,
                net_pct=100 * abs(expected - actual) / actual,
                gross=gross,
                gross_pct=100 * gross / actual,
            )
        )
    return rows


def metrics(sim: Sample, actual: Sample) -> tuple[Series, list[Row]]:
    # @spec SPEC-071#REQ-005 @adr ADR-045#DEC-005
    errors: Series = {}
    detail: list[Row] = []
    for metric in ("born", "deaths"):
        flow = running(sim.series[metric], actual.series[metric])
        detail.extend(dict(metric=metric, year=y, **r) for y, r in zip(YEARS, flow, strict=True))
        for key in LIMITS:
            errors[metric + "_" + key] = [r[key] for r in flow]
    errors["population"] = [
        100 * abs(p - x) / x
        for p, x in zip(sim.series["population"], actual.series["population"], strict=True)
    ]
    errors["pyramid"] = [distance(p, x) for p, x in zip(sim.pyramid, actual.pyramid, strict=True)]
    return errors, detail


def precision(observed: Sample, runs: list[Sample]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-071#REQ-005 @adr ADR-045#DEC-005
    values, detail = metrics(mean_path(runs), observed)
    limits = {f"{m}_{k}": t for m in ("born", "deaths") for k, t in LIMITS.items()}
    limits.update(population=0.25, pyramid=0.25)
    series = [metrics(path, observed)[0] for path in runs]
    summary: list[Row] = []
    for key, threshold in limits.items():
        worst = max(values[key])
        summary.append(
            dict(
                metric=key,
                limit=threshold,
                worst=worst,
                year=YEARS[values[key].index(worst)],
                passed=int(worst <= threshold),
                hits=sum(max(s[key]) <= threshold for s in series),
                runs=len(series),
            )
        )
    summary.append(
        dict(
            metric="joint",
            limit="",
            worst="",
            year="",
            passed=int(all(r["passed"] for r in summary)),
            hits=sum(all(max(s[k]) <= t for k, t in limits.items()) for s in series),
            runs=len(series),
        )
    )
    return summary, detail
