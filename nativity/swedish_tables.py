"""Regenerate compact SCB opening inputs and separate validation targets."""

import csv
import json
from collections import Counter
from pathlib import Path
from typing import Any
from urllib.request import Request, urlopen

# @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
ROOT = Path(__file__).resolve().parent
API = "https://api.scb.se/OV0104/v1/doris/sv/ssd/BE/BE0101/"


def fetch(table: str, **filters: list[str]) -> list[dict[str, Any]]:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    with urlopen(API + table, timeout=60) as response:
        variables = json.load(response)["variables"]
    query = [
        dict(
            code=v["code"],
            selection=dict(filter="item", values=filters.get(v["code"], v["values"])),
        )
        for v in variables
    ]
    body = json.dumps(dict(query=query, response={"format": "json"})).encode()
    with urlopen(
        Request(API + table, data=body, headers={"Content-Type": "application/json"}), timeout=60
    ) as response:
        return list(json.load(response)["data"])


def prepare(
    homes: list[dict[str, Any]],
    stocks: list[dict[str, Any]],
    births: list[dict[str, Any]],
    sizes: list[dict[str, Any]],
    year_end: int = 2023,
) -> None:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    groups: dict[tuple[int, int], Counter[str]] = {}
    for row in homes:
        h, role, sex, age, year = row["key"]
        assert year == str(year_end)
        g = groups.setdefault((int(sex), int(age.rstrip("+"))), Counter())
        n = int(row["values"][0])
        g["population"] += n
        if role in ("Bgift", "Bsamm"):
            key = "spouse" if role == "Bgift" else "cohab"
            g[key + ("_kids" if h in ("SBMB25", "ÖMB25") else "")] += n
        if role == "Bensf" and h in ("ESMB25", "ÖMB25"):
            g["single_kids"] += n
        if role == "BBarn" and h == "ESMB25":
            g["single_home"] += n
    for row in sizes:
        _, h, age, children, sex, year = row["key"]
        assert year == str(year_end)
        if children.startswith("M"):
            prefix = "single" if h == "ESMB25" else "pair"
            groups[int(sex), int(age.rstrip("+"))][prefix + children[1]] = int(row["values"][0])
    stock = {(int(r["key"][0]), int(r["key"][2])): int(r["values"][0]) for r in stocks}
    born: Counter[tuple[int, int]] = Counter()
    for row in births:
        _, age, _, year = row["key"]
        if age in ("us", "tot"):
            continue
        born[int(age.strip("-+")), int(year)] += int(row["values"][0])

    def rate(age: int, year: int) -> float:
        # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
        year = max(1968, year)
        return 2 * born[age, year] / (stock[age, year] + stock[age, year - 1])

    assert (
        # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
        sum(g["population"] for g in groups.values())
        == {2011: 9482855, 2015: 9851017, 2019: 10327589, 2023: 10551707}[year_end]
    )
    with (ROOT / f"se{year_end + 1}.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        keys = [
            "population",
            "spouse",
            "spouse_kids",
            "cohab",
            "cohab_kids",
            "single_kids",
            "single_home",
        ]
        keys.extend(f"{k}{i}" for k in ["pair", "single"] for i in [1, 2, 3])
        writer.writerow(["sex", "age", *keys, "older_mean", "birth_rate"])
        for (sex, age), g in sorted(groups.items()):
            # Approximate previous children aged 18+ using cohort-specific fertility.
            adjusted = age if sex == 2 else age - 2
            older = sum(
                rate(a, year_end - adjusted + a) for a in range(15, 50) if adjusted - a >= 18
            )
            recent = rate(age, year_end) if sex == 2 and 15 <= age <= 49 else 0
            writer.writerow([sex, age, *(g[k] for k in keys), round(older, 8), round(recent, 8)])
    if year_end != 2023:
        return
    # @spec SPEC-046#REQ-002 @adr ADR-020#DEC-002
    with (ROOT.parent / "docs" / "scb-mothers-2024.csv").open(
        "w", encoding="utf-8", newline=""
    ) as stream:
        writer = csv.writer(stream)
        writer.writerow(["age", "births"])
        writer.writerows((age, born[age, 2024]) for age in range(14, 50))


def main() -> None:
    # @spec SPEC-046#REQ-001 @adr ADR-020#DEC-001
    prepare(
        fetch("BE0101S/HushallT07", Tid=["2023"]),
        fetch(
            "BE0101A/BefolkningR1860N",
            Alder=[str(a) for a in range(15, 50)],
            Kon=["2"],
            Tid=[str(y) for y in range(1967, 2024)],
        ),
        fetch("BE0101H/FoddaK", Region=["00"]),
        fetch(
            "BE0101S/HushallT04kon", Region=["00"], Tid=["2023"], Hushallstyp=["ESMB25", "SBMB25"]
        ),
    )


if __name__ == "__main__":
    main()
