"""Retrieve and check Swedish pre-birth conditions. No fertility outcomes."""

import argparse
import csv
import json
from collections.abc import Iterable, Mapping
from itertools import product
from math import isfinite, sqrt
from pathlib import Path
from statistics import fmean
from urllib.parse import urlencode
from urllib.request import urlopen

from .backtest import Row

# @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
type Levels = tuple[float, float, float, float]
type Context = dict[tuple[int, int], Levels]
AGES = range(20, 45)
YEARS = range(2011, 2024)


def download(number: int, **codes: str) -> dict[tuple[str, ...], float]:
    # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
    # @spec SPEC-073#REQ-006 @adr ADR-047#DEC-006
    codes.setdefault("Tid", ",".join(map(str, YEARS)))
    query = urlencode({f"valueCodes[{k}]": v for k, v in codes.items()}, safe=",*[]")
    url = f"https://statistikdatabasen.scb.se/api/v2/tables/TAB{number}/data"
    with urlopen(f"{url}?lang=sv&outputFormat=json-stat2&{query}", timeout=45) as response:
        obj = json.load(response)
    if obj["id"] != list(codes):
        raise ValueError(f"Unexpected axes in TAB{number}")
    axes = []
    for k in obj["id"]:
        index = obj["dimension"][k]["category"]["index"]
        if sorted(index.values()) != list(range(len(index))):
            raise ValueError("Invalid index")
        if codes[k] != "*" and set(index) != set(codes[k].split(",")):
            raise ValueError("Incomplete axis")
        axes.append(sorted(index, key=index.get))
    result = {}
    for key, n in zip(product(*axes), obj["value"], strict=True):
        if not isinstance(n, (float, int)) or not isfinite(n) or n < 0:
            raise ValueError(f"Invalid value in TAB{number} {key}")
        result[key] = float(n)
    return result


def household(cells: Mapping[tuple[str, str], float]) -> tuple[float, float, float, float, float]:
    # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
    pairs = eligible = all_pairs = known = missing = 0.0
    for (kind, status), n in cells.items():
        if kind == "SAKNAS":
            missing += n
            continue
        known += n
        partner = status in ("Bsamm", "Bgift")
        if partner:
            all_pairs += n
        if kind == "SMUB" and partner:
            pairs += n
        if kind in ("ESUB", "SMUB", "OVRIUB") or status == "BBarn":
            eligible += n
    if not 0 < pairs <= eligible <= known or not pairs <= all_pairs <= known:
        raise ValueError("Invalid household denominator")
    return pairs, eligible, all_pairs, known, missing


def retrieve() -> list[Row]:
    # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
    ages = ",".join(map(str, AGES))
    households = download(
        1535, Hushallstyp="*", Hushallsstallning="*", Kon="2", Alder=ages, ContentsCode="*"
    )
    work = download(
        6514,
        Arbetskraftstillh="SYSP",
        TypData="O_DATA",
        Kon="1,2",
        Alder="20-24,25-34,35-44",
        ContentsCode="000007V1",
    )
    earnings = download(3556, Region="00", Kon="1+2", Alder=ages, ContentsCode="HE0110AF")
    prices = download(1149, Region="00", ContentsCode="BO0501N9")
    groups: dict[tuple[int, int], dict[tuple[str, str], float]] = {}
    for (kind, status, _, age, _, year), count in households.items():
        groups.setdefault((int(year), int(age)), {})[kind, status] = count
    result = []
    for y, a in product(YEARS, AGES):
        cells = groups[y, a]
        if len(cells) != 70:
            raise ValueError("Incomplete household table")
        pair, eligible, partners, known, missing = household(cells)
        group = "20-24" if a < 25 else "25-34" if a < 35 else "35-44"
        men, women = [work["SYSP", "O_DATA", sex, group, "000007V1", str(y)] for sex in ("1", "2")]
        result.append(
            dict(
                year=y,
                age=a,
                paired=int(pair),
                eligible=int(eligible),
                all_pairs=int(partners),
                known=int(known),
                missing=int(missing),
                employment_f=women,
                employment_m=men,
                income=earnings["00", "1+2", str(a), "HE0110AF", str(y)],
                price=prices["00", "BO0501N9", str(y)],
            )
        )
    return result


def parse(rows: Iterable[Row]) -> Context:
    # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
    context: Context = {}
    for r in rows:
        key = int(r["year"]), int(r["age"])
        if key in context:
            raise ValueError("Duplicate input")
        p, n, t, b, f, m, i, h = (
            float(r[k])
            for k in (
                "paired",
                "eligible",
                "all_pairs",
                "known",
                "employment_f",
                "employment_m",
                "income",
                "price",
            )
        )
        if (
            not all(isfinite(x) and x > 0 for x in (p, n, t, b, f, m, i, h))
            or not p <= n <= b
            or not p <= t <= b
            or max(f, m) > 100
        ):
            raise ValueError("Invalid input")
        context[key] = (p / n, sqrt(f * m) / 100, i / h, t / b)
    if set(context) != set(product(YEARS, AGES)):
        raise ValueError("Incomplete inputs")
    return context


def lagged(source: Context, year: int, age: int) -> Levels:
    # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
    if age - 1 not in AGES:
        return (1.0, 1.0, 1.0, 1.0)
    try:
        current = source[year - 1, age - 1]
        baseline = [source[y, age - 1] for y in range(2011, 2015)]
    except KeyError as exc:
        raise ValueError("Missing prior year") from exc
    p, e, h, a = [v / fmean(row[k] for row in baseline) for k, v in enumerate(current)]
    return p, e, h, a


def main() -> None:
    # @spec SPEC-073#REQ-001 @adr ADR-047#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = retrieve()
    parse(rows)
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
