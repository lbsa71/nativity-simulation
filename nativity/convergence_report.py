"""Evaluate the fixed founder sensitivity panel without repeating the simulation."""

import argparse
import csv
from pathlib import Path
from statistics import mean

from .convergence import BLOCK, CASES, HORIZON, SEEDS, SIZE, TICKS, Row, contrast, measure, stable

# @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
ENDS = range(BLOCK, HORIZON + 1, BLOCK)
PAIRS = [(case, "base") for case in CASES[1:]] + [
    ("young", "old"),
    ("rich", "poor"),
    ("high", "low"),
]
MARGINS = {
    "births": 5,
    "first": 10,
    "deaths": 10,
    "minor": 3,
    "older": 3,
    "partner": 3,
    "population": 5,
}
GROUPS = {
    "flows": ("births", "first", "deaths"),
    "composition": ("minor", "older", "partner"),
    "joint": tuple(MARGINS),
}


def checked_panel(
    rows: list[Row], *, seeds: range = SEEDS, cases: tuple[str, ...] = CASES, size: int = SIZE
) -> tuple[dict[tuple[int, str, int], Row], int | None]:
    # @spec SPEC-056#REQ-002 @adr ADR-030#DEC-002
    # @spec SPEC-055#REQ-001 @adr ADR-029#DEC-001
    panel = {(int(r["seed"]), r["case"], int(r["elapsed"])): r for r in rows}
    keys = {(s, c, t) for s in seeds for c in cases for t in ENDS}
    if panel.keys() != keys or len(rows) != len(keys):
        raise ValueError("Incomplete, unknown or duplicate trial")
    exits = []
    for seed in seeds:
        for case in cases:
            stock = remaining = size
            exit_tick = 0
            for end in ENDS:
                r = panel[seed, case, end]
                if int(r["opening"]) != stock:
                    raise ValueError("Opening stock mismatch")
                stock += int(r["births"]) - int(r["deaths"])
                if stock != int(r["population"]) or not 0 <= int(r["remaining"]) <= min(
                    stock, remaining
                ):
                    raise ValueError("Population ledger mismatch")
                remaining = int(r["remaining"])
                tick = int(r["exit_tick"] or 0)
                if (
                    (tick and remaining)
                    or (exit_tick and tick != exit_tick)
                    or (tick and not exit_tick and not (end - BLOCK) * TICKS < tick <= end * TICKS)
                    or (stock and not remaining and not tick)
                ):
                    raise ValueError("Inconsistent founder exit")
                exit_tick = tick
            exits.append(exit_tick if stock else 0)
    return panel, max(exits) if all(exits) else None


def metrics(r: Row) -> dict[str, float | None]:
    # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
    def rate(count: str, exposure: str, scale: int) -> float | None:
        # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
        ticks = int(r[exposure])
        return scale * int(r[count]) / ticks if ticks > 0 else None

    return {
        "births": rate("births", "person_ticks", 1000 * TICKS),
        "first": rate("first", "childless_ticks", 1000 * TICKS),
        "deaths": rate("deaths", "person_ticks", 1000 * TICKS),
        "minor": rate("minor_ticks", "person_ticks", 100),
        "older": rate("older_ticks", "person_ticks", 100),
        "partner": rate("partner_ticks", "adult_ticks", 100),
        "population": int(r["population"]) or None,
    }


def evaluate(rows: list[Row]) -> list[Row]:
    # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
    panel, latest = checked_panel(rows)
    data = {k: metrics(r) for k, r in panel.items()}
    scores = []
    for end in ENDS:
        eligible = latest is not None and latest <= (end - BLOCK) * TICKS
        for a, b in PAIRS:
            for name, margin in MARGINS.items():
                relative = name not in GROUPS["composition"]
                pairs = [(data[s, a, end][name], data[s, b, end][name]) for s in SEEDS]
                differences = [
                    contrast(x, y, relative) if x is not None and y is not None else None
                    for x, y in pairs
                ]
                result = measure(differences, margin)
                scores.append(
                    dict(
                        start=end - BLOCK,
                        end=end,
                        eligible=eligible,
                        a=a,
                        b=b,
                        metric=name,
                        unit="%" if relative else "pp",
                        margin=margin,
                        mean_a=mean(x for x, _ in pairs if x is not None)
                        if all(x is not None for x, _ in pairs)
                        else None,
                        mean_b=mean(y for _, y in pairs if y is not None)
                        if all(y is not None for _, y in pairs)
                        else None,
                        **result,
                    )
                )
    return scores


def convergence_years(scores: list[Row]) -> dict[str, int | None]:
    # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
    passed = {
        (r["end"], r["metric"], r["a"], r["b"])
        for r in scores
        if r["eligible"] and r["status"] == "pass"
    }
    groups = {name: (name,) for name in MARGINS} | GROUPS
    return {
        name: stable(
            [all((end, m, a, b) in passed for m in group for a, b in PAIRS) for end in ENDS]
        )
        for name, group in groups.items()
    }


def main() -> None:
    # @spec SPEC-055#REQ-002 @adr ADR-029#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with args.panel.open(encoding="utf-8", newline="") as stream:
        scores = evaluate(list(csv.DictReader(stream)))
    with args.output.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(scores[0]))
        writer.writeheader()
        writer.writerows(scores)
    print(convergence_years(scores))


if __name__ == "__main__":
    main()
