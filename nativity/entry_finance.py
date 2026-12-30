"""Sensitivity to monthly mortgage payments instead of purchase prices alone."""

import argparse
import csv
from itertools import product
from math import isfinite
from statistics import fmean

from .entry_context import YEARS, Context, download

# @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
MONTHS = range(1, 13)
FINANCE = ("new_loans", "outstanding")


def payment(percent: float) -> float:
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    if not isfinite(percent) or percent < 0:
        raise ValueError("Invalid loan rate")
    i = percent / 1200
    return float(i / (1 - (1 + i) ** -360)) if i else 1 / 360


def annual(monthly: dict[tuple[int, int], float]) -> dict[int, float]:
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    if set(monthly) != set(product(YEARS, MONTHS)):
        raise ValueError("Incomplete mortgage history")
    return {y: fmean(monthly[y, m] for m in MONTHS) for y in YEARS}


def adjusted(source: Context, rates: dict[int, float]) -> Context:
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    return {
        (y, a): (p, e, h / payment(rates[y]), all_pairs)
        for (y, a), (p, e, h, all_pairs) in source.items()
    }


def main() -> None:
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output")
    args = parser.parse_args()
    times = ",".join(f"{y}M{m:02}" for y, m in product(YEARS, MONTHS))
    data = download(
        5782,
        Referenssektor="1.1",
        Motpartssektor="2b",
        Avtal="0300,0400",
        Andamal="1.2",
        ContentsCode="000004ZV",
        Tid=times,
    )
    series = [
        annual(
            {(int(key[-1][:4]), int(key[-1][-2:])): x for key, x in data.items() if key[2] == code}
        )
        for code in ("0300", "0400")
    ]
    with open(args.output, "x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["year", *FINANCE])
        writer.writerows([y, series[0][y], series[1][y]] for y in YEARS)


if __name__ == "__main__":
    main()
