"""Whole-path Monte Carlo ranks with a separate pilot for fixed scaling."""

from dataclasses import dataclass
from math import isclose
from statistics import fmean, stdev

from .backtest import Row
from .cohort_path import Vector, distance
from .turning_dates import turns

# @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
type Series = dict[str, Vector]
type Scale = dict[str, list[tuple[float, float]]]
PRIMARY = ("born", "deaths", "first", "second", "third", "later", "timing")
YEARS = range(2016, 2025)


@dataclass
class Sample:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    series: Series
    pyramid: list[Vector]


def mean_path(paths: list[Sample]) -> Sample:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    return Sample(
        {
            k: [fmean(c) for c in zip(*(p.series[k] for p in paths), strict=True)]
            for k in paths[0].series
        },
        [
            [fmean(c) for c in zip(*year, strict=True)]
            for year in zip(*(p.pyramid for p in paths), strict=True)
        ],
    )


def mismatch(values: Vector, reference: list[Vector]) -> float:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    events = turns(dict(enumerate(values)), 1)
    return fmean(
        sum(events.get(i) != other.get(i) for i in range(1, len(values) - 1))
        for other in (turns(dict(enumerate(v)), 1) for v in reference)
    )


def diagnostics(path: Sample, center: Sample, initial: float, pilot: list[Vector]) -> Series:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    return dict(
        path.series,
        tv=[distance(a, b) for a, b in zip(path.pyramid, center.pyramid, strict=True)],
        timing=[mismatch([initial, *path.series["born"]], pilot)],
    )


def features(k: str, values: Vector) -> Vector:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    return [*values, sum(values)] if k in PRIMARY and k != "timing" else values


def fit(paths: list[Series]) -> Scale:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    return {
        k: [
            (fmean(c), (stdev(c) or 1.0) if k in ("timing", "tv") else max(stdev(c), 1.0))
            for c in zip(*(features(k, p[k]) for p in paths), strict=True)
        ]
        for k in paths[0]
        if not k.startswith("p_")
    }


def score(path: Series, scale: Scale) -> dict[str, float]:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    output = {}
    for k, stats in scale.items():
        z = [(x - m) / sd for x, (m, sd) in zip(features(k, path[k]), stats, strict=True)]
        output[k] = max(z) if k in ("timing", "tv") else max(map(abs, z))
    output["joint"] = max(v for k, v in output.items() if k in PRIMARY)
    return output


def rank(reference: Vector, observed: float) -> float:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    extreme = sum(x >= observed or isclose(x, observed, rel_tol=1e-13) for x in reference)
    return (extreme + 1) / (len(reference) + 1)


def band(values: Vector) -> tuple[float, float]:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    if len(values) != 1000:
        raise ValueError("Expected 1000 reference paths")
    ordered = sorted(values)
    return ordered[24], ordered[975]


def assess(
    observed: Sample,
    pilot: list[Sample],
    runs: list[Sample],
    controls: list[Sample],
    initial: float,
) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-071#REQ-003 @adr ADR-045#DEC-003
    center = mean_path(pilot)
    context = [[initial, *p.series["born"]] for p in pilot]
    actual = diagnostics(observed, center, initial, context)
    pilots = [diagnostics(p, center, initial, context) for p in pilot]
    settings = fit(pilots)
    timing_sd = stdev(p["timing"][0] for p in pilots)
    ref = [diagnostics(p, center, initial, context) for p in runs]
    stats = [score(v, settings) for v in ref]
    null = [score(diagnostics(p, center, initial, context), settings) for p in controls]
    ranks: list[Row] = []
    for key, value in score(actual, settings).items():
        values = [s[key] for s in stats]
        p = rank(values, value)
        ranks.append(
            dict(
                metric=key,
                statistic=value,
                extreme=round(p * (len(values) + 1)) - 1,
                p=p,
                reject=int(p <= 0.05),
                pilot=len(pilot),
                timing_pilot_sd=timing_sd if key == "timing" else "",
                runs=len(values),
                controls=len(null),
                false_reject=sum(rank(values, x[key]) <= 0.05 for x in null),
            )
        )
    bands: list[Row] = []
    for key, series in actual.items():
        for i, x in enumerate(series):
            dist = [s[key][i] for s in ref]
            low, high = band(dist)
            bands.append(
                dict(
                    metric=key,
                    year=2016 + i if len(series) > 1 else "all",
                    observed=x,
                    mean=fmean(dist),
                    low=low,
                    high=high,
                    inside=int(low <= x <= high),
                )
            )
    return ranks, bands
