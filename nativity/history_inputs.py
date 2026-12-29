"""Regenerate the Swedish annual series and the independent 2012 opening."""

import csv

from .swedish_tables import ROOT, fetch, prepare


def annual() -> None:
    # @spec SPEC-051#REQ-001 @adr ADR-025#DEC-001
    rows = fetch(
        "BE0101G/BefUtvKon1749",
        Kon=["1+2"],
        Tid=[str(y) for y in range(1749, 2026)],
        ContentsCode=["000000LV", "0000001H", "0000001F", "000000LX", "0000001G"],
    )
    with (ROOT / "annual.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["year", "population", "born", "deaths", "immigrants", "emigrants"])
        for row in rows:
            writer.writerow([row["key"][1], *["" if v == ".." else int(v) for v in row["values"]]])


def households() -> None:
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    opening(2011)
    migration()


def opening(year_end: int) -> None:
    # @spec SPEC-061#REQ-002 @adr ADR-035#DEC-002
    prepare(
        fetch("BE0101S/HushallT07", Tid=[str(year_end)]),
        fetch(
            "BE0101A/BefolkningR1860N",
            Alder=[str(a) for a in range(15, 50)],
            Kon=["2"],
            Tid=[str(y) for y in range(1967, year_end + 1)],
        ),
        fetch("BE0101H/FoddaK", Region=["00"], Tid=[str(y) for y in range(1968, year_end + 1)]),
        fetch(
            "BE0101S/HushallT04kon",
            Region=["00"],
            Tid=[str(year_end)],
            Hushallstyp=["ESMB25", "SBMB25"],
        ),
        year_end,
    )


def migration() -> None:
    # @spec SPEC-050#REQ-001 @adr ADR-024#DEC-001
    # @spec SPEC-059#REQ-001 @adr ADR-033#DEC-001
    profiles = fetch(
        "BE0101J/Flyttningar97",
        Region=["00"],
        Tid=[str(y) for y in range(2012, 2025)],
        ContentsCode=["BE0101AX", "BE0101AY"],
    )
    with (ROOT / "migration.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["year", "age", "sex", "immigrants", "emigrants"])
        for r in sorted(profiles, key=lambda x: x["key"][-1] == "2024"):
            _, age, sex, year = r["key"]
            if age != "tot":
                writer.writerow([year, age.rstrip("+"), sex, *map(int, r["values"])])


if __name__ == "__main__":
    annual()
    households()
