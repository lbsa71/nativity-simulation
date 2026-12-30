"""Descriptive audit only. Observed outcomes never enter the simulator."""

import argparse
import csv
from pathlib import Path
from statistics import fmean
from zipfile import ZipFile

from .backtest import Row
from .chance_score import YEARS
from .cohort_path import frames
from .entry_context import Context, parse
from .historical_bridge import DOCS, load


def profile(source: Context, rates: dict[tuple[int, int], float], y: int, start: int) -> Row:
    # @spec SPEC-073#REQ-005 @adr ADR-047#DEC-005
    ages = range(start, start + 5)
    p, e, h, all_pairs = map(fmean, zip(*(source[y - 1, a] for a in ages), strict=True))
    power = h / fmean(source[2015, a][2] for a in ages)
    return dict(
        year=y,
        age=start,
        first_per_1000=1000 * fmean(rates[y, a] for a in ages),
        prior=y - 1,
        couple_proxy_pct=100 * p,
        all_couples_pct=100 * all_pairs,
        employment_pct=100 * e,
        power_index=100 * power,
    )


def main() -> None:
    # @spec SPEC-073#REQ-005 @adr ADR-047#DEC-005
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with (DOCS / "conditions73.csv").open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    source = parse(rows)
    data = frames(load(DOCS / "swedish69.csv"))
    for r in rows:
        if (
            int(r["known"]) + int(r["missing"])
            != data[int(r["year"])].residents[2 * int(r["age"]) + 1]
        ):
            raise ValueError("Household total differs from SCB")
    rates = {}
    with ZipFile(args.archive) as z:
        for line in z.read("SWEmic.txt").decode("utf-8-sig").splitlines()[3:]:
            v = line.split()
            if v and int(v[0]) in YEARS and v[1].isdigit() and 20 <= int(v[1]) <= 44:
                key = int(v[0]), int(v[1])
                if key in rates or not 0 <= float(v[2]) <= 1:
                    raise ValueError("Invalid rate")
                rates[key] = float(v[2])
    report = [profile(source, rates, y, a) for y in YEARS for a in range(20, 45, 5)]
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(report[0]))
        writer.writeheader()
        writer.writerows(report)


if __name__ == "__main__":
    main()
