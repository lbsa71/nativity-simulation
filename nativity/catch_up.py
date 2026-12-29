"""Follow the birth-year diagonal in the published maternal age series."""

import argparse
import csv
from pathlib import Path
from statistics import mean

from .swedish_counts import Record, exposure


def profile(data: dict[int, Record], cohort: int) -> dict[int, float]:
    # @spec SPEC-058#REQ-001 @adr ADR-032#DEC-001
    result = {}
    total = 0.0
    for age in range(15, min(45, 2024 - cohort) + 1):
        y = cohort + age
        total += data[y][f"b{age}"] / exposure(data[y - 1], data[y], age)
        result[age] = total
    return result


def envelope(profiles: dict[int, dict[int, float]], age: int, cutoff: int) -> float:
    # @spec SPEC-058#REQ-002 @adr ADR-032#DEC-002
    completed = [p[45] - p[age] for year, p in profiles.items() if year + 45 <= cutoff]
    if len(completed) < 5:
        raise ValueError("Too few completed cohorts")
    return max(completed)


def analyze(data: dict[int, Record]) -> list[dict[str, float | None]]:
    # @spec SPEC-058#REQ-001 @adr ADR-032#DEC-001
    profiles = {c: profile(data, c) for c in range(1953, 1995)}
    results: list[dict[str, float | None]] = []
    target = mean(profiles[c][45] for c in range(1975, 1980))
    for c, p in profiles.items():
        age = max(p)
        row: dict[str, float | None] = dict(cohort=c, age=age, cumulative=p[age])
        row.update({f"through_{a}": p.get(a) for a in range(25, 46, 5)})
        # @spec SPEC-058#REQ-002 @adr ADR-032#DEC-002
        row.update(
            target=target if age < 45 else None,
            required=target - p[age] if age < 45 else None,
            largest=envelope(profiles, age, 2024) if age < 45 else None,
        )
        for a in (30, 34):
            # Positive excess means a past maximum would have understated recovery.
            row[f"excess_{a}"] = (
                (p[45] - p[a] - envelope(profiles, a, c + a)) if 1973 <= c <= 1979 else None
            )
        results.append(row)
    return results


def main() -> None:
    # @spec SPEC-058#REQ-001 @adr ADR-032#DEC-001
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.data.open(encoding="utf-8", newline="") as stream:
        rows = [{k: int(v) for k, v in r.items() if v != ""} for r in csv.DictReader(stream)]
    if [r["year"] for r in rows] != list(range(1967, 2025)):
        raise ValueError("Incomplete source")
    result = analyze({r["year"]: r for r in rows})
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(result[0]))
        writer.writeheader()
        writer.writerows(result)


if __name__ == "__main__":
    main()
