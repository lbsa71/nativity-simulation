"""Swedish live births by order and age reached during the calendar year."""

import csv
import json
from pathlib import Path
from typing import Any
from urllib.request import urlopen

from .parity import ORDERS

# @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
ROOT = Path(__file__).resolve().parents[1]
URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_fordager?geo=SE&lang=en"
SOURCE = ROOT / "docs/eurostat61.csv"


def check(v: list[int]) -> None:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    if len(v) != 6 or min(v) < 0 or v[0] != sum(v[1:]):
        raise ValueError("Birth order mismatch")


def extract(d: dict[str, Any]) -> None:
    # @spec SPEC-061#REQ-001 @adr ADR-035#DEC-001
    if (
        d["id"] != ["freq", "unit", "age", "ord_brth", "geo", "time"]
        or d["size"][:2] != [1, 1]
        or d["size"][4] != 1
    ):
        raise ValueError("Unexpected Eurostat axes")
    axes = {k: v["category"]["index"] for k, v in d["dimension"].items()}
    if axes["geo"] != {"SE": 0}:
        raise ValueError("Expected Sweden")
    with (ROOT / "nativity/annual.csv").open() as f:
        totals = {
            int(r["year"]): int(r["born"]) for r in csv.DictReader(f) if int(r["year"]) >= 2012
        }
    with (ROOT / "docs/scb-cohorts57.csv").open() as f:
        ages = {int(r["year"]): r for r in csv.DictReader(f)}
    rows = []
    for y in range(2012, 2025):
        cells = []
        for age in ("TOTAL", "Y10-14", *(f"Y{a}" for a in range(15, 50)), "Y_GE50", "UNK"):
            keys = [
                str(
                    (axes["age"][age] * len(axes["ord_brth"]) + axes["ord_brth"][o])
                    * len(axes["time"])
                    + axes["time"][str(y)]
                )
                for o in ("TOTAL", "1", "2", "3", "GE4", "UNK")
            ]
            # Empty cells can only contribute zero if all published margins close.
            v = [int(d["value"].get(k, 0)) for k in keys]
            check(v)
            if age[1:].isdigit() and int(age[1:]) <= 48 and v[0] != int(ages[y]["b" + age[1:]]):
                raise ValueError((y, age, "SCB age mismatch"))
            cells.append(v)
            rows.append(
                [y, age, *v, "".join(sorted({d.get("status", {}).get(k, "") for k in keys}))]
            )
        if cells[0][0] != totals[y] or cells[0] != list(map(sum, zip(*cells[1:], strict=True))):
            raise ValueError((y, "National totals mismatch"))
    with SOURCE.open("w", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        out.writerow(["year", "age", "total", *ORDERS, "unknown", "flags"])
        out.writerows(rows)


if __name__ == "__main__":
    with urlopen(URL, timeout=90) as response:
        extract(json.load(response))
