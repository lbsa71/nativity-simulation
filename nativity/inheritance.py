"""Isolated two-coordinate experiment. No link to a Swedish individual's traits."""

import argparse
import csv
from collections import defaultdict
from math import dist, sqrt
from pathlib import Path
from random import Random
from statistics import fmean, stdev

# @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
type Point = tuple[float, float]
type Pair = tuple[Point, Point]
OBSERVE = (0, 1, 5, 10, 25, 50, 100)


def child(father: Point, mother: Point) -> Point:
    # @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
    return father[0], mother[1]


def weight(father: Point, mother: Point, power: int) -> float:
    # @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
    return float((1 + dist(father, mother)) ** power)


def stats(pairs: list[Pair]) -> dict[str, float]:
    # @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
    points = [p for pair in pairs for p in pair]
    distances = [dist(a, b) for a, b in pairs]
    axes = list(zip(*points, strict=True))
    center = tuple(map(fmean, axes))
    return dict(
        distance=fmean(distances),
        compatibility=fmean(1 / (1 + d) for d in distances),
        distinct=fmean(len(set(axis)) for axis in axes),
        spread=sqrt(fmean(dist(p, center) ** 2 for p in points)),
        drift=dist(center, (0.5, 0.5)),
    )


def trajectory(n: int, seed: int, power: int) -> dict[int, dict[str, float]]:
    # @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
    if n < 2 or n % 2:
        raise ValueError("An even population is required")
    rng = Random(seed)
    people = [(rng.random(), rng.random()) for _ in range(n)]
    result = {}
    for step in range(max(OBSERVE) + 1):
        rng.shuffle(people)
        pairs = list(zip(people[::2], people[1::2], strict=True))
        if step in OBSERVE:
            result[step] = stats(pairs)
        if step == max(OBSERVE):
            break
        weights = [weight(a, b, power) for a, b in pairs]
        people = [child(a, b) for a, b in rng.choices(pairs, weights=weights, k=n)]
    return result


def main() -> None:
    # @spec SPEC-068#REQ-003 @adr ADR-042#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    with (folder / "vectors68.csv").open("x", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["size", "power", "generation", "metric", "mean", "two_se", "runs"])
        for n in (500, 5000):
            for power in (0, -1, 1):
                series: dict[tuple[int, str], list[float]] = defaultdict(list)
                for seed in range(701, 725):
                    for step, row in trajectory(n, seed, power).items():
                        for k, v in row.items():
                            series[step, k].append(v)
                for (step, k), values in series.items():
                    error = 2 * stdev(values) / sqrt(len(values))
                    writer.writerow([n, power, step, k, fmean(values), error, len(values)])


if __name__ == "__main__":
    main()
