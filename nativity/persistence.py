"""Estimate the persistence of one opening preference contrast."""

import argparse
import csv
from collections.abc import Sequence
from math import isclose, sqrt
from pathlib import Path
from statistics import mean, stdev

from .convergence import BLOCK, HORIZON, NEW_SEEDS, NEW_SIZE, TICKS, Row, contrast, measure, stable
from .convergence_report import ENDS, MARGINS, checked_panel

# @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
EXPOSURES = {"births": "person_ticks", "first": "childless_ticks"}
LIMITS = {k: MARGINS[k] for k in (*EXPOSURES, "population")} | {"cohort": 3}


def split(a: float, x: float, b: float, y: float) -> tuple[float, float]:
    """Difference in counts from exposure and rate, using both midpoints."""
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    if min(x, y) <= 0:
        raise ValueError("Both exposures must be positive")
    return (x - y) * (a / x + b / y) / 2, (x + y) * (a / x - b / y) / 2


def values(blocks: list[Row], metric: str) -> tuple[int, float]:
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    if metric == "population":
        return int(blocks[-1]["population"]), 1
    if metric == "cohort":
        n = int(blocks[0]["entrants"])
        mothers = int(blocks[0]["mothers"])
        if not 0 <= mothers <= n or n == 0:
            raise ValueError("Invalid cohort")
        return mothers, n / 100
    count = sum(int(r[metric]) for r in blocks)
    exposure = sum(int(r[EXPOSURES[metric]]) for r in blocks)
    if exposure <= 0 or count < 0:
        raise ValueError("Missing exposure or invalid count")
    return count, exposure / (1000 * TICKS)


def two_se(sample: Sequence[float]) -> float:
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    return 2 * stdev(sample) / sqrt(len(sample))


def score(metric: str, pairs: list[tuple[tuple[int, float], tuple[int, float]]]) -> Row:
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    high = [a / x for (a, x), _ in pairs]
    low = [b / y for _, (b, y) in pairs]
    result: Row = dict(high=mean(high), low=mean(low), margin=LIMITS[metric])
    result.update(
        measure(
            [contrast(a, b, metric != "cohort") for a, b in zip(high, low, strict=True)],
            LIMITS[metric],
        )
    )
    if metric in EXPOSURES:
        gaps, exposures, rates = [], [], []
        for (a, x), (b, y) in pairs:
            exposure, rate = split(a, x, b, y)
            if not isclose(exposure + rate, a - b, abs_tol=1e-8):
                raise ValueError("Count difference lost")
            gaps.append(a - b)
            exposures.append(exposure)
            rates.append(rate)
        for key, sample in (("gap", gaps), ("exposure", exposures), ("rate", rates)):
            result[key] = mean(sample)
            result[key + "_two_se"] = two_se(sample)
        result["dominant"] = (
            result["gap"] > result["gap_two_se"]
            and result["exposure"] - result["exposure_two_se"]
            > abs(result["rate"]) + result["rate_two_se"]
        )
    return result


def analyze(rows: list[Row]) -> list[Row]:
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    panel, latest = checked_panel(rows, seeds=NEW_SEEDS, cases=("high", "low"), size=NEW_SIZE)
    if not latest:
        raise ValueError("Unverified founder exit or extinction")
    for r in rows:
        if int(r["elapsed"]) + 27 > HORIZON and any(
            r[key] not in ("", None) for key in ("entrants", "mothers")
        ):
            raise ValueError("Incomplete cohort cannot be scored")
    results = []
    windows = [(end - BLOCK, end) for end in ENDS] + [(HORIZON - 2 * BLOCK, HORIZON)]
    for start, end in windows:
        for metric in LIMITS:
            if metric == "cohort" and end + 27 > HORIZON:
                continue
            if end - start > BLOCK and metric not in EXPOSURES:
                continue
            pairs = []
            for seed in NEW_SEEDS:
                a, b = [
                    values([panel[seed, c, t] for t in ENDS if start < t <= end], metric)
                    for c in ("high", "low")
                ]
                pairs.append((a, b))
            results.append(
                dict(
                    start=start,
                    end=end,
                    eligible=latest <= start * TICKS,
                    metric=metric,
                    **score(metric, pairs),
                )
            )
    return results


def summary(results: list[Row]) -> dict[str, int | None]:
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    passed = {
        (r["end"], r["metric"])
        for r in results
        if r["end"] - r["start"] == BLOCK and r["eligible"] and r["status"] == "pass"
    }
    return {
        m: stable([(end, m) in passed for end in ENDS if m != "cohort" or end + 27 <= HORIZON])
        for m in LIMITS
    }


def main() -> None:
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.panel.open(encoding="utf-8", newline="") as stream:
        results = analyze(list(csv.DictReader(stream)))
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    print(summary(results))


if __name__ == "__main__":
    main()
