"""Frozen SCB household and monthly prices for sibling controls."""

import argparse
import csv
from collections.abc import Iterable
from itertools import product
from math import isfinite
from pathlib import Path

from .backtest import Row
from .entry_context import download

# @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
type Months = dict[tuple[int, int], dict[str, float]]
DATES = tuple(product(range(2019, 2025), range(1, 13)))
GROUPS = ("SBMB1", "SBMB2", "SBMB")


def weights(values: list[float]) -> list[float]:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    if not values or not all(isfinite(x) and x > 0 for x in values):
        raise ValueError("Invalid weights")
    return [x / sum(values) for x in values]


def basket(levels: dict[str, float], shares: dict[str, float]) -> float:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    if levels.keys() != shares.keys():
        raise ValueError("Missing CPI division")
    keys = sorted(set(levels) - {"00", "04"})
    return sum(levels[k] * w for k, w in zip(keys, weights([shares[k] for k in keys]), strict=True))


def calendar(rows: Iterable[Row]) -> Months:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    out: Months = {}
    for row in rows:
        key = int(row["year"]), int(row["month"])
        vals = {k: float(v) for k, v in row.items() if k not in ("year", "month")}
        if key in out or not all(isfinite(x) and x > 0 for x in vals.values()):
            raise ValueError("Invalid month")
        out[key] = vals
    if set(out) != set(DATES):
        raise ValueError("Incomplete months")
    return out


def monthly() -> list[Row]:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    times = ",".join(f"{y}M{m:02}" for y, m in DATES)
    divisions = [f"{i:02}" for i in range(14)]
    cpi = download(6597, VaruTjanstegrupp="*", ContentsCode="0000080C", Tid=times)
    share = download(6597, VaruTjanstegrupp="*", ContentsCode="0000080F", Tid="2020M01")
    products = download(5160, Produktgrupp="4103,4502,4703", ContentsCode="000002ZJ", Tid=times)
    loans = download(
        5782,
        Referenssektor="1.1",
        Motpartssektor="2b",
        Avtal="0300,0400",
        Andamal="1.2",
        ContentsCode="000004ZV",
        Tid=times,
    )
    income = download(
        1123,
        Region="00",
        Alder="30-49",
        Hushallstyp="A60",
        InkomstTyp="DispInkExkl",
        ContentsCode="000006RT",
        Tid="2019,2020,2021,2022,2023,2024",
    )
    result = []
    for y, m in DATES:
        date = f"{y}M{m:02}"
        levels = {k: cpi[k, "0000080C", date] for k in divisions}
        index = basket(levels, {k: share[k, "0000080F", "2020M01"] for k in divisions})
        rent, flat, house = [products[k, "000002ZJ", date] for k in ("4103", "4502", "4703")]
        new, stock = [loans["1.1", "2b", k, "1.2", "000004ZV", date] for k in ("0300", "0400")]
        result.append(
            dict(
                year=y,
                month=m,
                nonhousing=index,
                cpi=levels["00"],
                rent=rent,
                flat=flat,
                house=house,
                new=new,
                stock=stock,
                real_income=income["00", "30-49", "A60", "DispInkExkl", "000006RT", str(y)],
            )
        )
    calendar(result)
    return result


def households() -> list[Row]:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    selection = dict(Upplatelseform="1,2,3", Hushallstyp=",".join(GROUPS))
    people = download(4479, **selection, ContentsCode="000000XM", Tid="2020")
    spending = download(4377, **selection, ContentsCode="000000XI,000000RK", Tid="2020")
    check = download(
        4377,
        Upplatelseform="123",
        Hushallstyp=",".join(GROUPS),
        ContentsCode="000000XI,000000XJ",
        Tid="2020,2021,2024",
    )
    rows = []
    for k, g in enumerate(GROUPS, 1):
        for t in ("1", "2", "3"):
            rows.append(
                dict(
                    prior=k,
                    group=g,
                    tenure=t,
                    persons=people[t, g, "000000XM", "2020"],
                    income_ksek=spending[t, g, "000000RK", "2020"],
                    housing_pct=spending[t, g, "000000XI", "2020"],
                    **{
                        f"{name}_{y}": check["123", g, code, str(y)]
                        for y in ("2020", "2021", "2024")
                        for name, code in (("total_pct", "000000XI"), ("margin_pp", "000000XJ"))
                    },
                )
            )
    return rows


def save(path: Path, rows: list[Row]) -> None:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    # @spec SPEC-075#REQ-001 @adr ADR-049#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    months, types = monthly(), households()
    folder.mkdir(exist_ok=True, parents=True)
    save(folder / "monthly75.csv", months)
    save(folder / "households75.csv", types)


if __name__ == "__main__":
    main()
