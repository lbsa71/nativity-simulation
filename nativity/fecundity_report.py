"""Check Swedish progression, partner changes and the equal-exposure counterfactual."""

import argparse
import csv
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path

from .age_panel import SEEDS, Row
from .decision_report import stages
from .fecundity_panel import RULES, design
from .first_report import Data, spread
from .maternal_report import compare, evaluate
from .parity_report import read
from .partner_controls import experiment
from .partner_follow import former, progression
from .progression_report import comparisons, verify


def paired(a: list[tuple[int, int]], b: list[tuple[int, int]]) -> tuple[float, float]:
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    def estimates(v: list[tuple[int, int]]) -> list[float]:
        # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
        n = sum(x for x, _ in v)
        total = sum(y for _, y in v)
        return [(n - x) / (total - y) for x, y in [(0, 0), *v]]

    diff = [100 * (x - y) for x, y in zip(estimates(a), estimates(b), strict=True)]
    return diff[0], spread(diff[1:])


def partner_tables(folder: Path, follow: list[Row]) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    seen = set()
    parents: dict[int, set[int]] = defaultdict(set)
    for r in read(folder / "parents67.csv"):
        parents[int(r["seed"])].add(int(r["person"]))
    if set(parents) != set(SEEDS):
        raise ValueError("Incomplete opening parents")
    past = {(rule, group): Counter[str]() for rule in RULES for group in ("all", "childless")}
    totals: dict[tuple[str, int, str], Counter[str]] = defaultdict(Counter)
    with (folder / "events67.csv").open() as f:
        for key, rows in groupby(
            csv.DictReader(f), lambda r: (r["rule"], r["mode"], int(r["seed"]))
        ):
            if key in seen:
                raise ValueError("Repeated partner history")
            seen.add(key)
            rule, mode, seed = key
            stream = [(float(r["at"]), int(r["person"]), int(r["other"]), r["event"]) for r in rows]
            if mode == "free":
                past[rule, "all"].update(former(stream))
                past[rule, "childless"].update(former(stream, opening_parents=parents[seed]))
            else:
                for (prior, label), counts in progression(stream).items():
                    totals[rule, prior, label].update(counts)
    if seen != {(r, m, s) for s, a, m, r in design() if a == "reference"}:
        raise ValueError("Incomplete histories")
    fields = sorted({k for c in past.values() for k in c} | {"reunion", "both_birth_no_shared"})
    original = []
    for (rule, group), c in past.items():
        if c["n"] != sum(
            c[k] for k in ("failed", "exit_first", "split_first", "pregnant_first")
        ) or c["failed"] != sum(c[k] for k in ("stay", "exit", "separated")):
            raise ValueError("First attempts not reconciled")
        original.append(dict(rule=rule, group=group, **{k: c[k] for k in fields}))
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    cohort = {(r["rule"], r["prior"]): r["n"] for r in follow if r["months"] == 36}
    partners = []
    for (rule, prior), n in cohort.items():
        if sum(v["n"] for (r, k, _), v in totals.items() if r == rule and k == prior) != n:
            raise ValueError("Birth cohort not reconciled")
        for label in ("same", "different", "unknown", "other_first", "exit", "no_start"):
            v = totals[rule, prior, label]
            out: Row = dict(rule=rule, prior=prior, group=label, n=v["n"])
            for name in ("preg6", "preg12", "preg24", "birth24", "split24", "exit24"):
                out[name] = v[name] if label in ("same", "different", "unknown") else None
            partners.append(out)
    return original, partners


def contrasts(
    groups: dict[tuple[str, str], Data], cells: list[Row], follow: list[Row]
) -> tuple[list[Row], list[Row]]:
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    extra: list[Row] = []
    for arm in ("reference", "restart_reference"):
        modes = ("exact", "live") if arm == "reference" else ("exact",)
        runs = {
            rule: evaluate(
                arm,
                groups[arm, rule],
                [r for r in cells if r["arm"] == arm and r["rule"] == rule],
                modes,
            )
            for rule in ("pair", "individual", "matched")
        }
        for ref in ("individual", "matched"):
            _, results = compare(
                arm, "pair", runs[ref], runs["pair"], groups[arm, "pair"], groups[arm, ref]
            )
            extra.extend(dict(reference=ref, **r) for r in results)
    samples = {(r["rule"], int(r["prior"]), int(r["months"]), int(r["seed"])): r for r in follow}
    diffs = []
    for prior in (1, 2):
        for m in (12, 24, 36, 60, 96):
            for outcome in ("attempt", "pregnant", "delivery"):
                pairs = {}
                for rule in RULES:
                    sample = [samples[rule, prior, m, s] for s in SEEDS]
                    pairs[rule] = [(int(r[outcome]), int(r["n"])) for r in sample]
                for ref in ("individual", "matched"):
                    delta, error = paired(pairs["pair"], pairs[ref])
                    diffs.append(
                        dict(
                            reference=ref,
                            prior=prior,
                            months=m,
                            outcome=outcome,
                            delta_pp=delta,
                            paired_two_se=error,
                        )
                    )
    return extra, diffs


def main() -> None:
    # @spec SPEC-067#REQ-003 @adr ADR-041#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    folder = args.folder
    groups = verify(read(folder / "panel67.csv"), design())
    cells = read(folder / "cohorts67.csv")
    follow = read(folder / "follow67.csv")
    cohort = stages(follow, RULES)
    paths, scores, rates = comparisons(groups, cells, args.archive, RULES)
    extra, diffs = contrasts(groups, cells, follow)
    # @spec SPEC-067#REQ-002 @adr ADR-041#DEC-002
    past, partners = partner_tables(folder, cohort)
    controlled = [
        dict(rule=rule, history=h, **experiment(rule, h))
        for rule in RULES
        for h in ("all", "failed", "one", "two")
    ]
    for name, rows in [
        ("scenarios", controlled),
        ("former", past),
        ("partners", partners),
        ("stages", cohort),
        ("paths", paths),
        ("rates", rates),
        ("contrasts", scores),
        ("paired", extra),
        ("effects", diffs),
    ]:
        with (folder / (name + "67.csv")).open("x", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
