"""Compact Swedish stock references, one pair of counts per five-year band."""

import csv
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path

from .swedish_tables import fetch

# @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
TABLE = Path(__file__).with_name("pyramid.csv")


def bins(cells: Iterable[tuple[int, int, int]]) -> list[int]:
    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
    values = [0] * 42
    for female, age, count in cells:
        values[2 * min(age // 5, 20) + female] += count
    return values


def reference(group: list[int], total: int) -> dict[str, object]:
    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
    return dict(values=group, total=total, residual=sum(group) - total)


def references() -> dict[int, dict[str, object]]:
    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
    with TABLE.open(encoding="utf-8") as stream:
        return {
            int(y): reference(list(map(int, values)), int(n))
            for y, n, *values in csv.reader(stream)
        }


def main() -> None:
    # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
    historical = fetch("BE0101A/BefolkningR1860N", Tid=[str(y) for y in range(1860, 2025)])
    recent = fetch(
        "BE0101A/BefolkningR1860NCKM",
        Kon=["1", "2"],
        Alder=[str(i) for i in range(100)] + ["100+1"],
        Tid=["2025"],
    )
    years: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
    totals: dict[int, int] = defaultdict(int)
    for row in historical + recent:
        age, sex, year = row["key"]
        n = int(row["values"][0])
        if age == "tot":
            totals[int(year)] += n
        else:
            years[int(year)].append((int(sex) - 1, int(age.split("+")[0]), n))
    totals[2025] = int(
        fetch("BE0101G/BefUtvKon1749", Kon=["1+2"], ContentsCode=["000000LV"], Tid=["2025"])[0][
            "values"
        ][0]
    )
    result = []
    for year in range(1860, 2026):
        group = bins(years[year])
        if year < 2025 and (len(years[year]) != 222 or totals[year] <= 0):
            raise ValueError(f"incomplete age cells in {year}")
        if year == 2025 and len(years[year]) != 202:
            raise ValueError("incomplete 2025")
        result.append([year, totals[year], *group])
    with TABLE.open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream).writerows(result)


if __name__ == "__main__":
    main()
