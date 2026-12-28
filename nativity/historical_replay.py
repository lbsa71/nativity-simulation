"""Replay observed population stocks and flows at a common age resolution."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from collections.abc import Iterator
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import mean
from typing import TextIO

# @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
type Group = tuple[str, int]
SEXES = ("1", "2")

# @spec SPEC-031#REQ-002 @spec SPEC-031#REQ-003 @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
type Flow = tuple[int, int, int, int]
FLOW_FIELDS = ("births", "deaths", "immigration", "emigration")


# @spec SPEC-031#REQ-001 @spec SPEC-031#REQ-003 @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
@dataclass(frozen=True)
class Observation:
    population: int
    flows: Flow | None


# @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
@dataclass(frozen=True)
class AgeTable:
    open_age: int
    cells: dict[Group, Observation]


# @spec SPEC-031#REQ-002 @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
@dataclass(frozen=True)
class Comparison:
    implied_population: int
    residual: int
    cell_mae: float


# @spec SPEC-031#REQ-002 @adr ADR-009#DEC-002
@dataclass(frozen=True)
class NegativeCell:
    sex: str
    age: int
    implied: int


# @spec SPEC-031#REQ-002 @adr ADR-009#DEC-002
@dataclass(frozen=True)
class Stopped:
    year: int
    cells: list[NegativeCell]


# @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
@dataclass(frozen=True)
class YearResult:
    year: int
    observed_population: int
    one_year: Comparison
    continuous: Comparison | None
    stock_difference: int
    flow_differences: dict[str, int]
    national_residual: int


# @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
@dataclass(frozen=True)
class Report:
    start_year: int
    end_year: int
    open_age: int
    years: list[YearResult]
    stopped: Stopped | None


# @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
# @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def _count(value: str | None, field: str) -> int:
    if value is None or not value.isascii() or not value.isdecimal():
        raise ValueError(f"Expected a nonnegative integer for {field}")
    return int(value)


# @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
# @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def _flows(row: dict[str, str]) -> Flow | None:
    if all(row.get(field) == "" for field in FLOW_FIELDS):
        return None
    births, deaths, immigration, emigration = (
        _count(row.get(field), field) for field in FLOW_FIELDS
    )
    return births, deaths, immigration, emigration


# @spec SPEC-031#REQ-001 @spec SPEC-031#REQ-003 @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def _read_rows(stream: TextIO, fields: tuple[str, ...]) -> Iterator[dict[str, str]]:
    reader = csv.DictReader(stream)
    headings = reader.fieldnames or ()
    missing = [field for field in fields if field not in headings]
    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    if missing:
        raise ValueError(f"Missing required CSV columns: {', '.join(missing)}")
    return reader


# @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
# @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def read_age_series(stream: TextIO) -> dict[int, AgeTable]:
    tables: dict[int, dict[Group, Observation]] = defaultdict(dict)
    open_groups: dict[int, set[Group]] = defaultdict(set)
    for row in _read_rows(stream, ("year", "sex", "age", "population", *FLOW_FIELDS)):
        year = _count(row.get("year"), "year")
        label = row.get("age") or ""
        sex = row.get("sex")
        # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
        if sex is None or sex not in SEXES:
            raise ValueError(f"Unknown sex code in {year}: {sex}")
        key = (sex, _count(label.removesuffix("+"), "age"))
        # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
        if key in tables[year]:
            raise ValueError(f"Duplicate age and sex cell in {year}: {key}")
        if label.endswith("+"):
            open_groups[year].add(key)
        tables[year][key] = Observation(_count(row.get("population"), "population"), _flows(row))

    observations: dict[int, AgeTable] = {}
    for year, cells in tables.items():
        open_age = max(age for _, age in cells)
        expected = {(sex, age) for sex in SEXES for age in range(open_age + 1)}
        # @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-001 @adr ADR-010#DEC-003
        if (
            open_age < 1
            or cells.keys() != expected
            or open_groups[year] != {(sex, open_age) for sex in SEXES}
        ):
            raise ValueError(f"Expected complete age and sex groups through an open age in {year}")
        observations[year] = AgeTable(open_age, cells)
    return observations


# @spec SPEC-031#REQ-001 @spec SPEC-031#REQ-003 @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def read_national_series(stream: TextIO) -> dict[int, Observation]:
    observations: dict[int, Observation] = {}
    for row in _read_rows(stream, ("year", "population", *FLOW_FIELDS)):
        year = _count(row.get("year"), "year")
        # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
        if year in observations:
            raise ValueError(f"Duplicate national observation in {year}")
        observations[year] = Observation(_count(row.get("population"), "population"), _flows(row))
    return observations


# @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
# @spec SPEC-033#REQ-002 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-002 @adr ADR-010#DEC-003
def _stock(table: AgeTable, open_age: int) -> Counter[Group]:
    stock: Counter[Group] = Counter()
    for (sex, age), cell in table.cells.items():
        stock[sex, min(age, open_age)] += cell.population
    return stock


# @spec SPEC-031#REQ-002 @spec SPEC-031#REQ-003 @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-002 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-002 @adr ADR-010#DEC-003
def _net(flow: Flow) -> int:
    births, deaths, immigration, emigration = flow
    return births - deaths + immigration - emigration


# @spec SPEC-031#REQ-001 @spec SPEC-031#REQ-002 @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def _closing_flows(
    table: AgeTable, open_age: int, year: int
) -> tuple[Counter[Group], dict[str, int]]:
    net: Counter[Group] = Counter()
    totals = dict.fromkeys(FLOW_FIELDS, 0)
    for (sex, age), cell in table.cells.items():
        # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
        if cell.flows is None:
            raise ValueError(f"Missing flow counts in {year} for sex {sex}, age {age}")
        # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
        if age != 0 and cell.flows[0] != 0:
            raise ValueError(f"Births must be assigned to age zero in {year}")
        net[sex, min(age, open_age)] += _net(cell.flows)
        for field, value in zip(FLOW_FIELDS, cell.flows, strict=True):
            totals[field] += value
    return net, totals


# @spec SPEC-031#REQ-002 @adr ADR-009#DEC-001
# @spec SPEC-033#REQ-002 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-002 @adr ADR-010#DEC-003
def _advance(opening: Counter[Group], flows: Counter[Group], open_age: int) -> Counter[Group]:
    closing = flows.copy()
    for (sex, age), count in opening.items():
        closing[sex, min(age + 1, open_age)] += count
    return closing


# @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def _compare(observed: Counter[Group], implied: Counter[Group]) -> Comparison:
    residuals = [count - implied[group] for group, count in observed.items()]
    return Comparison(implied.total(), sum(residuals), mean(map(abs, residuals)))


# @spec SPEC-031#REQ-001 @spec SPEC-031#REQ-002 @spec SPEC-031#REQ-003
# @adr ADR-009#DEC-001 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def replay(
    age_data: dict[int, AgeTable],
    national: dict[int, Observation],
    start_year: int,
    end_year: int,
) -> Report:
    # @spec SPEC-031#REQ-001 @adr ADR-009#DEC-001
    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    if start_year > end_year:
        raise ValueError("Start year must be at or before end year")
    for year in range(start_year - 1, end_year + 1):
        if year not in age_data or year not in national:
            raise ValueError(f"Missing observations for {year}")

    open_age = min(age_data[year].open_age for year in range(start_year - 1, end_year + 1))
    # @spec SPEC-031#REQ-002 @adr ADR-009#DEC-002
    previous = carried = _stock(age_data[start_year - 1], open_age)
    stopped = None
    results: list[YearResult] = []
    for year in range(start_year, end_year + 1):
        table = age_data[year]
        observed = _stock(table, open_age)
        net, totals = _closing_flows(table, open_age, year)
        one_year = _compare(observed, _advance(previous, net, open_age))
        previous = observed
        continuous = None
        # @spec SPEC-031#REQ-002 @adr ADR-009#DEC-002
        # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
        if stopped is None:
            carried = _advance(carried, net, open_age)
            negative = [
                NegativeCell(sex, age, count) for (sex, age), count in carried.items() if count < 0
            ]
            if negative:
                stopped = Stopped(year, negative)
            else:
                continuous = _compare(observed, carried)

        # @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
        # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
        reference = national[year]
        if reference.flows is None:
            raise ValueError(f"Missing national flow counts in {year}")
        results.append(
            YearResult(
                year,
                observed.total(),
                one_year,
                continuous,
                observed.total() - reference.population,
                {
                    field: totals[field] - total
                    for field, total in zip(FLOW_FIELDS, reference.flows, strict=True)
                },
                reference.population - national[year - 1].population - _net(reference.flows),
            )
        )
    return Report(start_year, end_year, open_age, results, stopped)


# @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    parser.add_argument("--start-year", type=int, default=1968)
    parser.add_argument("--end-year", type=int, default=1999)
    parser.add_argument("--age-data", type=Path, default=Path("docs/scb-age-sex-1967-1999.csv"))
    parser.add_argument(
        "--national-data", type=Path, default=Path("docs/scb-national-1967-1999.csv")
    )
    args = parser.parse_args()
    try:
        with args.age_data.open(newline="", encoding="utf-8-sig") as file:
            age_data = read_age_series(file)
        with args.national_data.open(newline="", encoding="utf-8-sig") as file:
            national = read_national_series(file)
        result = replay(age_data, national, args.start_year, args.end_year)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(asdict(result), indent=2))
    # @spec SPEC-031#REQ-002 @adr ADR-009#DEC-002
    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    return int(result.stopped is not None)


# @spec SPEC-031#REQ-003 @adr ADR-009#DEC-002
# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
if __name__ == "__main__":
    raise SystemExit(main())
