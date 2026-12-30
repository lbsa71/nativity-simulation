"""Swedish transaction and residence inputs for the first-birth stress tests."""

import argparse
import csv
from collections.abc import Iterable
from itertools import product
from math import isfinite
from pathlib import Path
from statistics import fmean

from .backtest import Row
from .entry_context import AGES, download

# @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
# Svensk Mäklarstatistik, När marknaden svänger fort, table 1.
DAYS = {"flat": {2021: 16, 2022: 21, 2023: 30}, "house": {2021: 19, 2022: 25, 2023: 37}}
MARKET = ("delay", "partial", "volume", "recent", "older", "volume_no_rate")
YEARS = (2022, 2023)


def loss(prices: dict[int, float], year: int, start: int) -> float:
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    return fmean(prices[year - n] > prices[year] for n in range(start, start + 3))


def drag(channel: str, row: Row) -> float:
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    if channel == "delay":
        return (float(row["days"]) - float(row["previous"])) / 365
    sales, normal = float(row["sales"]), float(row["normal"])
    if not (0 <= sales and 0 < normal and isfinite(sales + normal)):
        raise ValueError("Invalid transaction count")
    share = float(row[channel]) if channel in ("recent", "older") else 1.0
    if channel == "partial":
        share = 0.25
    if channel not in MARKET or not 0 <= share <= 1:
        raise ValueError("Invalid sales exposure")
    return share * max(0.0, 1 - sales / normal)


def modifiers(channel: str, rows: Iterable[Row]) -> dict[tuple[int, int], float]:
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    expected = set(product(YEARS, AGES, DAYS))
    total: dict[tuple[int, int], float] = {}
    factors: dict[tuple[int, int], float] = {}
    for row in rows:
        year, age = int(row["year"]), int(row["age"])
        item = year, age, str(row["tenure"])
        if item not in expected:
            raise ValueError("Unexpected or duplicate residence cell")
        expected.remove(item)
        key = year + 1, age + 1
        share = float(row["share"])
        total[key] = total.get(key, 0) + share
        factors[key] = factors.get(key, 1) - share * drag(channel, row)
        if not 0 <= share <= total[key] <= 1 or not isfinite(factors[key]):
            raise ValueError("Invalid residence shares or sales data")
    if expected:
        raise ValueError("Incomplete residence table")
    return factors


def retrieve() -> list[Row]:
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    living = download(
        1268,
        Region="00",
        Boendeform="SMAG,SMBO,FBBO,TOT",
        Alder=",".join(map(str, AGES)),
        Kon="2",
        ContentsCode="0000031S",
        Tid="2022,2023",
    )
    result = []
    for tenure, table, count, price, kinds in (
        ("flat", 1151, "BO0501R6", "BO0501R7", ("SMBO", "FBBO")),
        ("house", 1166, "BO0501O3", "BO0501O4", ("SMAG",)),
    ):
        period = range(2015, 2024)
        data = download(
            table, Region="00", ContentsCode=f"{count},{price}", Tid=",".join(map(str, period))
        )
        prices = {y: data["00", price, str(y)] for y in period}
        normal = fmean(data["00", count, str(y)] for y in range(2018, 2021))
        for y, a in product(YEARS, AGES):
            residents = {
                k: living["00", k, str(a), "2", "0000031S", str(y)] for k in (*kinds, "TOT")
            }
            result.append(
                dict(
                    year=y,
                    age=a,
                    tenure=tenure,
                    share=sum(residents[k] for k in kinds) / residents["TOT"],
                    sales=data["00", count, str(y)],
                    normal=normal,
                    days=DAYS[tenure][y],
                    previous=DAYS[tenure][y - 1],
                    price_ksek=prices[y],
                    recent=loss(prices, y, 1),
                    older=loss(prices, y, 5),
                )
            )
    return result


def main() -> None:
    # @spec SPEC-073#REQ-007 @adr ADR-047#DEC-007
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = retrieve()
    for channel in MARKET:
        modifiers(channel, rows)
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
