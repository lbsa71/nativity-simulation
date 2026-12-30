"""Harmonise the archived SCB tables through 2024 without allocating residuals."""

import argparse
import csv
import json
from collections import Counter
from collections.abc import Iterator
from itertools import product
from pathlib import Path
from typing import Any

from .backtest import source
from .historical_archive import join_series
from .historical_replay import FLOW_FIELDS, AgeTable, Observation, read_age_series, replay

# @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
DOCS = Path(__file__).resolve().parents[1] / "docs"


def decode(raw: dict[str, Any]) -> Iterator[tuple[dict[str, str], int]]:
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    axes = []
    for key, size in zip(raw["id"], raw["size"], strict=True):
        indexes = raw["dimension"][key]["category"]["index"]
        if sorted(indexes.values()) != list(range(size)):
            raise ValueError("Invalid JSON-stat order")
        axes.append(sorted(indexes, key=indexes.get))
    for codes, v in zip(product(*axes), raw["value"], strict=True):
        if type(v) is not int or v < 0:
            raise ValueError("Missing or negative age count")
        yield dict(zip(raw["id"], codes, strict=True)), v


def extract(folder: Path, dest: Path) -> None:
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    cells: Counter[tuple[int, str, int, str]] = Counter()
    codes = {
        "0000053A": "population",
        "BE0101E2": "births",
        "BE0101D8": "deaths",
        "BE0101AX": "immigration",
        "BE0101AY": "emigration",
    }
    for table in (5890, 1264, 959, 1212):
        path = folder / f"scb-tab{table}-2000-2024-replay.json"
        for row, n in decode(json.loads(path.read_text(encoding="utf-8-sig"))):
            if row.get("Region", "00") != "00" or row.get("AlderModer", "tot") != "tot":
                raise ValueError("Expected national totals")
            label = row.get("Alder", "0")
            if label == "tot":
                continue
            age = min(95, int(label.rstrip("+")))
            field = codes[row["ContentsCode"]]
            cells[int(row["Tid"]), row["Kon"], age, field] += n
    with dest.open("x", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["year", "sex", "age", "population", *FLOW_FIELDS])
        for y, sex, a in product(range(1999, 2025), ("1", "2"), range(96)):
            values: list[int | str] = []
            for field in ("population", *FLOW_FIELDS):
                key = y, sex, a, field
                if y == 1999 and field != "population":
                    values.append("")
                elif key in cells or (a and field == "births"):
                    values.append(cells[key])
                else:
                    raise ValueError(f"Missing cell {key}")
            writer.writerow([y, sex, a if a != 95 else "95+", *values])


def stock(table: AgeTable) -> list[int]:
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    values = [0] * 192
    for (sex, age), cell in table.cells.items():
        values[2 * min(age, 95) + int(sex) - 1] += cell.population
    return values


def load(tail: Path) -> dict[int, AgeTable]:
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    def read(path: Path) -> dict[int, AgeTable]:
        # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
        with path.open(encoding="utf-8-sig") as file:
            return read_age_series(file)

    early = join_series(
        read(DOCS / "scb-age-sex-1965-1967.csv"), read(DOCS / "scb-age-sex-1967-1999.csv")
    )
    late = read(tail)
    if stock(early[1999]) != stock(late[1999]):
        raise ValueError("1999 overlap differs")
    return late | early


def verify_flow(y: int, delta: dict[str, int], archive: dict[int, dict[str, int]]) -> None:
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    if 1968 <= y <= 1999:
        if archive.get(y) != delta:
            raise ValueError(f"Different legacy series in {y}")
    elif any(delta.values()):
        raise ValueError(f"Unexpected flow mismatch in {y}")


def audit(tables: dict[int, AgeTable]) -> list[dict[str, Any]]:
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    with (DOCS / "legacy69.csv").open(encoding="utf-8") as file:
        archive = {
            int(r["year"]): {k: int(r[k]) for k in FLOW_FIELDS} for r in csv.DictReader(file)
        }
    national = {}
    for year, (n, b, d, i, e) in source().items():
        if year >= 1965 and i is not None and e is not None:
            national[year] = Observation(n, (b, d, i, e))
    if sum(stock(tables[1965])) != national[1965].population:
        raise ValueError("Opening stock mismatch")
    result = replay(tables, national, 1966, 2024)
    if result.stopped:
        raise ValueError(str(result.stopped))
    rows = []
    for r in result.years:
        assert r.continuous is not None
        verify_flow(r.year, r.flow_differences, archive)
        if r.stock_difference:
            raise ValueError(f"Mismatch {r.year} {r.stock_difference} {r.flow_differences}")
        rows.append(
            dict(
                year=r.year,
                observed=r.observed_population,
                residual=r.national_residual,
                implied=r.continuous.implied_population,
                cumulative=r.continuous.residual,
                mae=r.continuous.cell_mae,
            )
        )
    return rows


if __name__ == "__main__":
    # @spec SPEC-069#REQ-001 @adr ADR-043#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("dest", type=Path)
    args = parser.parse_args()
    extract(args.folder, args.dest)
    print(audit(load(args.dest))[-1])
