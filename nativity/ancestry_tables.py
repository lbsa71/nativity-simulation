"""Build compact historical survival and maternal age inputs from SCB."""

import csv
from collections import Counter

from .swedish_tables import ROOT, fetch


def main() -> None:
    # @spec SPEC-053#REQ-001 @adr ADR-027#DEC-001
    mortality = fetch(
        "BE0101I/LivslangdEttariga",
        ContentsCode=["BE0101A¤"],
        Tid=[str(y) for y in range(1960, 2024)],
    )
    births = fetch("BE0101H/FoddaK", Region=["00"], Tid=[str(y) for y in range(1968, 2007)])
    by_age: Counter[tuple[int, int]] = Counter()
    for r in births:
        _, age, _, year = r["key"]
        if age not in ("us", "tot"):
            by_age[int(year), int(age.strip("-+"))] += int(r["values"][0])
    with (ROOT / "parents.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["year", "age", "sex", "mortality_per_1000", "births_by_mother_age"])
        for r in mortality:
            sex, a, y = map(int, r["key"])
            value = r["values"][0]
            writer.writerow(
                [
                    y,
                    a,
                    sex,
                    "" if value == ".." else value,
                    by_age.get((y, a), "") if sex == 2 else "",
                ]
            )


if __name__ == "__main__":
    main()
