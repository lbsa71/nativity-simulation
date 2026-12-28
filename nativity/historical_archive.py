"""Verify the 1966–1967 SCB archive and run the age replay through 1999."""

import argparse
import json
from collections import Counter, defaultdict
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import TextIO

from nativity.historical_replay import (
    FLOW_FIELDS,
    SEXES,
    AgeTable,
    Group,
    Observation,
    _advance,
    _closing_flows,
    _count,
    _read_rows,
    _stock,
    read_age_series,
    read_national_series,
    replay,
)

ARCHIVE_YEARS = (1966, 1967)
REGISTER_FIELDS = ("registry_in", "registry_out")
CONTROL_FIELDS = ("opening", *FLOW_FIELDS, *REGISTER_FIELDS, "observed")
# @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
PUBLISHED_REGISTER_BANDS = tuple((start, start + 4) for start in range(0, 90, 5))


# @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
@dataclass(frozen=True)
class Transfer:
    age_start: int
    age_end: int
    direction: str
    count: int


# @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
@dataclass(frozen=True)
class GroupBalance:
    age_start: int
    age_end: int | None
    observed_population: int
    implied_before_transfers: int
    transfers: list[Transfer]
    adjusted_residual: int


# @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
def verify_counts(actual: Mapping[str, int], control: Mapping[str, int], context: str) -> None:
    for field, expected in control.items():
        if actual.get(field) != expected:
            raise ValueError(f"{context}: {field} is {actual.get(field)}, expected {expected}")


# @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
def read_controls(stream: TextIO, *, by_sex: bool) -> dict[tuple[int, str], dict[str, int]]:
    dimensions = ("year", "sex") if by_sex else ("year",)
    controls: dict[tuple[int, str], dict[str, int]] = {}
    for row in _read_rows(stream, (*dimensions, *CONTROL_FIELDS)):
        year = _count(row.get("year"), "year")
        sex = row["sex"] if by_sex else ""
        key = (year, sex)
        if key in controls or (by_sex and sex not in SEXES):
            raise ValueError(f"Invalid or duplicate control row: {key}")
        controls[key] = {field: _count(row.get(field), field) for field in CONTROL_FIELDS}
    return controls


# @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
def read_transfers(stream: TextIO) -> dict[tuple[int, str], list[Transfer]]:
    transfers: dict[tuple[int, str], list[Transfer]] = defaultdict(list)
    # scb-register-age-groups-1966-1967.csv preserves both directions and their printed bounds.
    # @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
    fields = ("year", "sex", "direction", "age_start", "age_end", "count")
    for row in _read_rows(stream, fields):
        year = _count(row.get("year"), "year")
        sex, direction = row["sex"], row["direction"]
        if year not in ARCHIVE_YEARS or sex not in SEXES or direction not in REGISTER_FIELDS:
            raise ValueError(f"Invalid transfer key: {year}, {sex}, {direction}")
        transfers[year, sex].append(
            Transfer(
                _count(row.get("age_start"), "age_start"),
                _count(row.get("age_end"), "age_end"),
                direction,
                _count(row.get("count"), "count"),
            )
        )
    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    expected = Counter(
        (
            year,
            sex,
            direction,
            start,
            8 if (year, direction, start) == (1967, "registry_in", 5) else end,
        )
        for year in ARCHIVE_YEARS
        for sex in SEXES
        for direction in REGISTER_FIELDS
        for start, end in PUBLISHED_REGISTER_BANDS
    )
    actual = Counter(
        (year, sex, row.direction, row.age_start, row.age_end)
        for (year, sex), rows in transfers.items()
        for row in rows
    )
    if actual != expected:
        raise ValueError(
            "Expected all published register rows. "
            f"Missing: {sorted(expected - actual)}. Unexpected: {sorted(actual - expected)}."
        )
    return transfers


# @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
def compare_groups(
    sex: str,
    observed: Counter[Group],
    implied: Counter[Group],
    transfers: list[Transfer],
    open_age: int,
) -> list[GroupBalance]:
    breaks = {0, open_age + 1}
    for direction in REGISTER_FIELDS:
        prior_end = -1
        groups = sorted(
            (row for row in transfers if row.direction == direction), key=lambda row: row.age_start
        )
        for row in groups:
            if not 0 <= row.age_start <= row.age_end < open_age:
                raise ValueError(f"Invalid transfer bounds: {row}")
            if row.age_start <= prior_end:
                raise ValueError(f"Overlapping transfer groups: {row}")
            prior_end = row.age_end
            breaks.update((row.age_start, row.age_end + 1))

    # A boundary inside a published group would allocate some of its transfers by age.
    bounds = sorted(
        p for p in breaks if not any(row.age_start < p <= row.age_end for row in transfers)
    )
    comparisons: list[GroupBalance] = []
    for start, stop in zip(bounds[:-1], bounds[1:], strict=True):
        matching = [row for row in transfers if start <= row.age_start < stop]
        gross = sum(implied[sex, age] for age in range(start, stop))
        stock = sum(observed[sex, age] for age in range(start, stop))
        adjusted = gross + _register_change(matching)
        comparisons.append(
            GroupBalance(
                start,
                stop - 1 if stop <= open_age else None,
                stock,
                gross,
                matching,
                stock - adjusted,
            )
        )
    return comparisons


# @spec SPEC-033#REQ-002 @adr ADR-010#DEC-002
def _register_change(transfers: list[Transfer]) -> int:
    return sum(row.count if row.direction == "registry_in" else -row.count for row in transfers)


# @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-002 @adr ADR-010#DEC-001 @adr ADR-010#DEC-002
def audit_archive(
    archive: dict[int, AgeTable],
    transfers: dict[tuple[int, str], list[Transfer]],
    by_sex: dict[tuple[int, str], dict[str, int]],
    national: dict[tuple[int, str], dict[str, int]],
) -> list[dict[str, object]]:
    # scb-age-sex-1965-1967.csv contains population only in the opening year.
    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    if any(cell.flows is not None for cell in archive[1965].cells.values()):
        raise ValueError("1965 opening stock must have blank flows")
    open_age = min(archive[year].open_age for year in (1965, *ARCHIVE_YEARS))
    carried: dict[str, int] = {}
    report: list[dict[str, object]] = []
    for year in ARCHIVE_YEARS:
        current = archive[year]
        previous = _stock(archive[year - 1], open_age)
        observed = _stock(current, open_age)
        net, _ = _closing_flows(current, open_age, year)
        implied = _advance(previous, net, open_age)
        summed: Counter[str] = Counter()
        for sex in SEXES:
            rows = transfers[year, sex]
            measurements: Counter[str] = Counter()
            measurements["opening"] = sum(previous[sex, age] for age in range(open_age + 1))
            measurements["observed"] = sum(observed[sex, age] for age in range(open_age + 1))
            for (cell_sex, _), cell in current.cells.items():
                if sex == cell_sex and cell.flows is not None:
                    measurements.update(dict(zip(FLOW_FIELDS, cell.flows, strict=True)))
            for direction in REGISTER_FIELDS:
                measurements[direction] = sum(
                    row.count for row in rows if row.direction == direction
                )
            verify_counts(measurements, by_sex[year, sex], f"{year} sex {sex}")
            summed.update(measurements)

            # Only the sex totals can carry transfers through later birthdays.
            carried.setdefault(sex, measurements["opening"])
            carried[sex] += sum(net[sex, age] for age in range(open_age + 1)) + _register_change(
                rows
            )
            verify_counts(
                {"carried": carried[sex]},
                {"carried": measurements["observed"]},
                f"{year} sex {sex}",
            )
            report.append(
                {
                    "year": year,
                    "sex": sex,
                    "verified_counts": dict(measurements),
                    "adjusted_continuous_population": carried[sex],
                    "groups": [
                        asdict(row)
                        for row in compare_groups(sex, observed, implied, rows, open_age)
                    ],
                }
            )
        verify_counts(summed, national[year, ""], f"{year} national")
    return report


# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
def join_series(archive: dict[int, AgeTable], later: dict[int, AgeTable]) -> dict[int, AgeTable]:
    if archive.keys() != {1965, *ARCHIVE_YEARS}:
        raise ValueError("Expected the archived stock and flows for 1965–1967")
    earlier = archive[1967]
    if earlier.open_age != later[1967].open_age or _stock(earlier, earlier.open_age) != _stock(
        later[1967], earlier.open_age
    ):
        raise ValueError("Archived and later 1967 stock cells differ")
    return later | archive


# @spec SPEC-033#REQ-001 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-001 @adr ADR-010#DEC-003
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("docs"))
    args = parser.parse_args()
    directory: Path = args.data_dir
    try:
        with (directory / "scb-age-sex-1965-1967.csv").open(
            newline="", encoding="utf-8-sig"
        ) as file:
            archive = read_age_series(file)
        with (directory / "scb-register-age-groups-1966-1967.csv").open(
            newline="", encoding="utf-8-sig"
        ) as file:
            transfers = read_transfers(file)
        with (directory / "scb-sex-1966-1967-adjustments.csv").open(
            newline="", encoding="utf-8-sig"
        ) as file:
            by_sex = read_controls(file, by_sex=True)
        with (directory / "scb-national-1958-1967-adjustments.csv").open(
            newline="", encoding="utf-8-sig"
        ) as file:
            controls = read_controls(file, by_sex=False)
        audit = audit_archive(archive, transfers, by_sex, controls)

        with (directory / "scb-age-sex-1967-1999.csv").open(
            newline="", encoding="utf-8-sig"
        ) as file:
            ages = join_series(archive, read_age_series(file))
        with (directory / "scb-national-1967-1999.csv").open(
            newline="", encoding="utf-8-sig"
        ) as file:
            national = read_national_series(file)
        seam = national[1967]
        if seam.flows is None:
            raise ValueError("Missing national flows at the 1967 join")
        verify_counts(
            {"observed": seam.population, **dict(zip(FLOW_FIELDS, seam.flows, strict=True))},
            {field: controls[1967, ""][field] for field in ("observed", *FLOW_FIELDS)},
            "1967 national join",
        )
        national[1965] = Observation(controls[1966, ""]["opening"], None)
        for year in ARCHIVE_YEARS:
            row = controls[year, ""]
            national[year] = Observation(
                row["observed"],
                (row["births"], row["deaths"], row["immigration"], row["emigration"]),
            )
        extended = replay(ages, national, 1966, 1999)
        comparable = replay(ages, national, 1967, 1999)
        control = replay(ages, national, 1968, 1999)
    # @spec SPEC-033#REQ-001 @adr ADR-010#DEC-001
    except (OSError, KeyError, ValueError) as error:
        parser.error(str(error))
    # @spec SPEC-033#REQ-002 @spec SPEC-033#REQ-003 @adr ADR-010#DEC-002 @adr ADR-010#DEC-003
    print(
        json.dumps(
            {
                "archive_balances": audit,
                "1966_migration_age_basis": (
                    "Published ages treated as closing ages. Reference date unconfirmed."
                ),
                "gross_replay": asdict(extended),
                "1967_start_gross_replay": asdict(comparable),
                "1968_start_gross_replay": asdict(control),
            },
            indent=2,
        )
    )
    # @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
    return int(any(report.stopped is not None for report in (extended, comparable, control)))


# @spec SPEC-033#REQ-003 @adr ADR-010#DEC-003
if __name__ == "__main__":
    raise SystemExit(main())
