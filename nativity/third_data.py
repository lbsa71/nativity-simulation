"""Swedish household uncertainty and independent third-birth diagnostics."""

import argparse
import json
from pathlib import Path
from statistics import fmean
from urllib.request import Request, urlopen
from zipfile import ZipFile

from .backtest import Row
from .pressure_data import save

# @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
URL = "https://statistik.konj.se/PxWeb/api/v1/sv/KonjBar/hushall/hushall.px"
MONTHS = {f"{2021 + i // 12}M{i % 12 + 1:02}": i + 1 for i in range(4, 39)}
GROUPS = ["100", "302", "303"]


def retrieve() -> list[Row]:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    axes = ["Fråga", "Serie", "Grupp", "Period"]
    choices = [["Q140"], ["O"], GROUPS, list(MONTHS)]
    body = dict(
        query=[
            dict(code=k, selection=dict(filter="item", values=v))
            for k, v in zip(axes, choices, strict=True)
        ],
        response=dict(format="json"),
    )
    request = Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urlopen(request, timeout=45) as response:
        result = json.load(response)
    if [r["code"] for r in result["columns"][:-1]] != axes:
        raise ValueError("Unexpected KI dimensions")
    rows = []
    for r in result["data"]:
        question, serie, g, m = r["key"]
        if (question, serie) != ("Q140", "O"):
            raise ValueError("Unexpected KI series")
        rows.append(dict(group=g, month=m, balance=float(r["values"][0])))
    calendars(rows)
    return rows


def calendars(rows: list[Row]) -> dict[str, dict[int, float]]:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    data: dict[str, dict[int, float]] = {g: {} for g in GROUPS}
    for r in rows:
        months = data[r["group"]]
        m = MONTHS[r["month"]]
        if m in months:
            raise ValueError("Duplicate KI month")
        months[m] = float(r["balance"])
    for series in data.values():
        signal(series, 2022)
    return data


def signal(series: dict[int, float], year: int, lag: int = 9) -> float:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    if set(series) != set(MONTHS.values()) or not all(-100 <= x <= 100 for x in series.values()):
        raise ValueError("Invalid uncertainty panel")
    ref = fmean(series[i] for i in range(5, 10))
    return (
        sum(
            max(0.0, ref - v)
            for i, v in series.items()
            if year >= 2022 and 2021 + (i - 1 + lag) // 12 == year
        )
        / 1200
    )


def progression(second: float, third: float) -> float:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    if not 0 <= third <= second or second <= 0:
        raise ValueError("Invalid cumulative births")
    return third / second


def standard(rates: list[float], exposure: list[float]) -> float:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    return sum(r * x for r, x in zip(rates, exposure, strict=True))


def table(z: ZipFile, name: str) -> list[list[str]]:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    return [
        line.split()
        for line in z.read("SWE" + name + ".txt").decode("utf-8-sig").splitlines()[3:]
        if line.strip()
    ]


def cohorts(z: ZipFile) -> list[Row]:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    cells = {(int(r[0]), int(r[1])): r for r in table(z, "cft") if r[1].isdigit()}
    rows = []
    for age in (35, 38, 40, 42, 45, 50):
        for y in range(2005, 2025):
            r = cells[y - age, age]
            rows.append(
                dict(
                    cohort=y - age,
                    age=age,
                    year=y,
                    second=float(r[11]),
                    third=float(r[16]),
                    fraction=progression(float(r[11]), float(r[16])),
                )
            )
    return rows


def ages(z: ZipFile) -> list[Row]:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    grids = []
    for name, i in (("mic", 4), ("exposRRpac", 4), ("birthsRRbo", 5)):
        cells = {
            (int(r[0]), int(r[1])): float(r[i])
            for r in table(z, name)
            if r[1].isdigit() and 25 <= int(r[1]) < 45 and 2016 <= int(r[0]) <= 2024
        }
        if len(cells) != 180 or min(cells.values()) < 0:
            raise ValueError("Incomplete Swedish ages")
        grids.append(cells)
    rates, exposure, births = grids
    rows = []
    for y in range(2016, 2025):
        for a, b in [(25, 30), (30, 35), (35, 40), (40, 45), (25, 45)]:
            group = range(a, b)
            x = [exposure[y, i] for i in group]
            current = [rates[y, i] for i in group]
            actual = sum(births[y, i] for i in group)
            if abs(standard(current, x) - actual) > 0.0000051 * sum(x) + 0.01 * len(group):
                raise ValueError("Inconsistent third rates and exposures")
            rows.append(
                dict(
                    year=y,
                    ages=f"{a}-{b - 1}",
                    equal_weight_per_1000=1000 * fmean(current),
                    two_child_years=sum(x),
                    third=actual,
                    at_2019_rates=standard([rates[2019, i] for i in group], x),
                )
            )
    return rows


def main() -> None:
    # @spec SPEC-077#REQ-001 @adr ADR-051#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    with ZipFile(args.archive) as z:
        a, c = ages(z), cohorts(z)
    ki = retrieve()
    args.folder.mkdir(parents=True, exist_ok=False)
    for name, rows in (("age", a), ("cohorts", c), ("uncertainty", ki)):
        save(args.folder / f"{name}77.csv", rows)


if __name__ == "__main__":
    main()
