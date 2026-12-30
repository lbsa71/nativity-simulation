"""Validate opening controls and publish aggregate progression diagnostics."""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

from .age_panel import ROOT, SEEDS, SIZE, Row
from .first_panel import ARMS
from .first_report import Data, Paths, spread
from .maternal_report import compare, evaluate, rates
from .parity_report import ledger, read
from .progression_panel import RULES, design, switches


def reconcile(row: Row) -> None:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    n = int(row["n"])
    if (
        sum(
            int(row[k])
            for k in (
                "no_attempt_or_pregnancy",
                "attempt_no_pregnancy",
                "pregnancy_no_birth",
                "delivery",
            )
        )
        != n
        or int(row["pregnant"]) != int(row["pregnancy_no_birth"]) + int(row["delivery"])
        or int(row["exit"]) + int(row["delivery"]) > n
    ):
        raise ValueError("Broken follow-up accounting")


def verify(
    rows: list[Row], jobs: list[tuple[int, str, str, str]] | None = None
) -> dict[tuple[str, str], Data]:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    groups: dict[tuple[str, str], Data] = defaultdict(dict)
    for row in rows:
        ledger(row)
        key = row["mode"], int(row["seed"]), int(row["year"])
        group = groups[row["arm"], row["rule"]]
        if key in group:
            raise ValueError("Repeated annual trial")
        group[key] = row
    expected = 0
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    for s, arm, mode, rule in design() if jobs is None else jobs:
        opening = SIZE
        for y in range(ARMS[arm][0], 2025):
            expected += 1
            r = groups[arm, rule][mode, s, y]
            if int(r["opening"]) != opening:
                raise ValueError("Annual mismatch")
            opening += (
                int(r["born"]) - int(r["deaths"]) + int(r["immigrants"]) - int(r["emigrants"])
            )
            if opening != int(r["closing"]):
                raise ValueError("Population imbalance")
            if mode == "live":
                control = groups[arm, "control"][mode, s, y]
                if r["b1"] != control["b1"] or int(r["fallback"]):
                    raise ValueError("Live first birth quotas changed")
    if len(rows) != expected:
        raise ValueError("Missing or unexpected runs")
    return groups


def summaries(stock: list[Row], follow: list[Row]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-065#REQ-001 @adr ADR-039#DEC-001
    counts: dict[tuple[str, ...], Counter[str]] = defaultdict(Counter)
    samples: dict[tuple[str, ...], Counter[str]] = defaultdict(Counter)
    observed = {}
    key: tuple[str, ...]
    for r in stock:
        key = (r["arm"], r["rule"], r["prior"])
        idx = (*key, r["seed"], r["mode"])
        if idx in observed:
            raise ValueError("Duplicate opening")
        observed[idx] = {k: int(r[k]) for k in ("n", "trying", "pregnant", "live")}
        if r["mode"] == "free":
            samples[key].update(observed[idx])
    if len(stock) != len(design()) * 2:
        raise ValueError("Incomplete openings")
    for seed, arm, mode, rule in design():
        for k in ("1", "2"):
            v = observed[arm, rule, k, str(seed), mode]
            base = observed[arm, "control", k, str(seed), mode]
            if v != observed[arm, rule, k, str(seed), "free"] or v["n"] != base["n"]:
                raise ValueError("Initial risk set changed")
            if rule != "conditional":
                for field, off in zip(("trying", "pregnant"), switches(rule), strict=True):
                    if v[field] != (0 if off else base[field]):
                        raise ValueError("Opening switch failed")
    seen = set()
    for r in follow:
        reconcile(r)
        key = (r["rule"], r["group"], r["prior"], r["months"], r["label"])
        if (*key, r["seed"]) in seen:
            raise ValueError("Duplicate follow-up")
        seen.add((*key, r["seed"]))
        values = {
            k: int(v)
            for k, v in r.items()
            if k not in ("seed", "arm", "mode", "rule", "group", "prior", "months", "label")
        }
        counts[key].update(values)
    for rule in RULES:
        for prior in ("1", "2"):
            opening = samples["reference", rule, prior]
            for group, months in (
                ("opening", ("12", "36")),
                ("birth", ("12", "24", "36", "60", "96")),
            ):
                key = rule, group, prior
                n = counts[*key, "12", "all"]["n"]
                for m in months:
                    if (
                        not n
                        or counts[*key, m, "all"]["n"] != n
                        or any((*key, m, "all", str(s)) not in seen for s in SEEDS)
                    ):
                        raise ValueError("Missing cohort")
                    if group == "opening" and (
                        n != opening["n"]
                        or any(
                            counts.get((*key, m, state), Counter())["n"] != opening[state]
                            for state in ("pregnant", "trying")
                        )
                    ):
                        raise ValueError("Opening follow-up mismatch")
    initial = [dict(arm=a, rule=r, prior=k, **c) for (a, r, k), c in sorted(samples.items())]
    progression = [
        dict(rule=r, group=g, prior=k, months=m, label=label, **c)
        for (r, g, k, m, label), c in sorted(counts.items())
    ]
    return initial, progression


def check_control(arm: str, runs: list[Paths]) -> None:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    frozen = read(ROOT / "docs/paths64.csv")
    checked = 0
    for row in frozen:
        if row["arm"] == arm and row["rule"] == "weighted":
            estimated = runs[0][row["mode"]][int(row["year"])][row["metric"]]
            if abs(estimated - float(row["rebuilt"])) > 1e-6:
                raise ValueError("SPEC-064 replay changed")
            checked += 1
    if checked != 3 * sum(len(series) for series in runs[0].values()):
        raise ValueError("Incomplete reference")


def comparisons(
    groups: dict[tuple[str, str], Data], histories: list[Row], archive: Path, rules: tuple[str, ...]
) -> tuple[list[Row], list[Row], list[Row]]:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    # @spec SPEC-066#REQ-002 @adr ADR-040#DEC-002
    if not rules or rules[0] != "control":
        raise ValueError("Expected paired reference first")
    annual = []
    scores = []
    checks: list[Row] = []
    for arm in ("reference", "restart_reference"):
        modes = ("exact", "live") if arm == "reference" else ("exact",)
        control = groups[arm, "control"]
        for rule in rules:
            data = groups[arm, rule]
            cells = [r for r in histories if r["arm"] == arm and r["rule"] == rule]
            runs = evaluate(arm, data, cells, modes)
            if rule == "control":
                check_control(arm, runs)
                baseline = runs
            paths, results = compare(arm, rule, baseline, runs, data, control)
            for row in paths:
                m, y, k = row["mode"], row["year"], row["metric"]
                row["paired_two_se"] = spread(
                    [a[m][y][k] - b[m][y][k] for a, b in zip(runs[1:], baseline[1:], strict=True)]
                )
            annual.extend(paths)
            scores.extend(results)
            if arm == "reference":
                checks.extend(dict(rule=rule, **r) for r in rates(archive, control, data))
    return annual, scores, checks


def main() -> None:
    # @spec SPEC-065#REQ-002 @adr ADR-039#DEC-002
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    folder = args.folder
    groups = verify(read(folder / "panel65.csv"))
    stock, follow = summaries(read(folder / "stock65.csv"), read(folder / "follow65.csv"))
    histories = read(folder / "cohorts65.csv")
    annual, scores, checks = comparisons(groups, histories, args.archive, RULES)
    for name, rows in [
        ("initial65", stock),
        ("stages65", follow),
        ("paths65", annual),
        ("contrasts65", scores),
        ("rates65", checks),
    ]:
        with (folder / (name + ".csv")).open("x", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
