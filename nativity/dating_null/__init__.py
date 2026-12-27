"""Exact synthetic diagnostic for dating-app selection effects."""

from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass
from fractions import Fraction
from itertools import product
from typing import Literal, TextIO

# @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
type Support = Literal["low", "high"]

# @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
type Relationship = Literal["never_formed", "separated", "stayed_together"]

# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
type StratumField = Literal["pre_app_desire", "support"]

# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
type Stratum = tuple[bool | Support, ...]

# @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
SUPPORT_LEVELS: tuple[Support, ...] = ("low", "high")


# @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
@dataclass(frozen=True, slots=True)
class CohortCell:
    """One exactly weighted branch of the synthetic cohort."""

    pre_app_desire: bool
    support: Support
    app_user: bool
    relationship: Relationship
    followup_desire: bool
    weight: Fraction


# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
@dataclass(frozen=True, slots=True)
class Comparison:
    """Exact exposure comparison for one relationship population."""

    population: str
    app_users: Fraction
    nonusers: Fraction
    raw_gap: Fraction
    desire_adjusted_gap: Fraction
    joint_adjusted_gap: Fraction


# @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
def _app_probability(pre_app_desire: bool) -> Fraction:
    return Fraction(3, 4) if pre_app_desire else Fraction(1, 4)


# @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
def _relationship_probabilities(app_user: bool, support: Support) -> tuple[Fraction, Fraction]:
    form_probability = {
        (False, "low"): Fraction(1, 4),
        (False, "high"): Fraction(1, 2),
        (True, "low"): Fraction(1, 2),
        (True, "high"): Fraction(3, 4),
    }[(app_user, support)]
    # @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
    stay_probability = {
        (False, "low"): Fraction(1, 2),
        (False, "high"): Fraction(3, 4),
        (True, "low"): Fraction(1, 2),
        (True, "high"): Fraction(1, 2),
    }[(app_user, support)]
    return form_probability, stay_probability


# @spec SPEC-030#REQ-001 @spec SPEC-030#REQ-003 @adr ADR-008#DEC-001
def _followup_probability(
    pre_app_desire: bool,
    support: Support,
    app_user: bool,
    app_user_followup_shift: Fraction,
) -> Fraction:
    probability = {
        (False, "low"): Fraction(1, 8),
        (False, "high"): Fraction(3, 8),
        (True, "low"): Fraction(5, 8),
        (True, "high"): Fraction(7, 8),
    }[(pre_app_desire, support)]
    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-001
    return probability + (app_user_followup_shift if app_user else Fraction())


# @spec SPEC-030#REQ-001 @spec SPEC-030#REQ-003 @adr ADR-008#DEC-001
def build_fixture(
    app_user_followup_shift: Fraction = Fraction(),
) -> tuple[CohortCell, ...]:
    """Enumerate the controlled cohort and both independent outcome stages."""

    cells: list[CohortCell] = []
    baseline_weight = Fraction(512)
    for pre_app_desire, support, app_user in product((False, True), SUPPORT_LEVELS, (False, True)):
        app_probability = _app_probability(pre_app_desire)
        exposure_weight = baseline_weight * (app_probability if app_user else 1 - app_probability)
        form_probability, stay_probability = _relationship_probabilities(app_user, support)
        # @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
        relationship_probabilities: tuple[tuple[Relationship, Fraction], ...] = (
            ("never_formed", 1 - form_probability),
            ("separated", form_probability * (1 - stay_probability)),
            ("stayed_together", form_probability * stay_probability),
        )
        followup_probability = _followup_probability(
            pre_app_desire,
            support,
            app_user,
            app_user_followup_shift,
        )
        # @spec SPEC-030#REQ-001 @adr ADR-008#DEC-001
        for (relationship, relationship_probability), followup_desire in product(
            relationship_probabilities, (False, True)
        ):
            outcome_probability = (
                followup_probability if followup_desire else 1 - followup_probability
            )
            cells.append(
                CohortCell(
                    pre_app_desire=pre_app_desire,
                    support=support,
                    app_user=app_user,
                    relationship=relationship,
                    followup_desire=followup_desire,
                    weight=exposure_weight * relationship_probability * outcome_probability,
                )
            )
    return tuple(cells)


# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
def _population_cells(cohort: tuple[CohortCell, ...], population: str) -> tuple[CohortCell, ...]:
    if population == "start_cohort":
        return cohort
    # @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
    if population == "formed_couple":
        return tuple(cell for cell in cohort if cell.relationship != "never_formed")
    # @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
    if population == "stayed_together":
        return tuple(cell for cell in cohort if cell.relationship == "stayed_together")
    raise ValueError(f"unknown population: {population}")


# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
def _total(cells: tuple[CohortCell, ...], *, app_user: bool | None = None) -> Fraction:
    return sum(
        (cell.weight for cell in cells if app_user is None or cell.app_user == app_user),
        start=Fraction(),
    )


# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
def _mean(cells: tuple[CohortCell, ...], *, app_user: bool) -> Fraction:
    denominator = _total(cells, app_user=app_user)
    numerator = sum(
        (cell.weight for cell in cells if cell.app_user == app_user and cell.followup_desire),
        start=Fraction(),
    )
    return numerator / denominator


# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
def _stratum(cell: CohortCell, fields: tuple[StratumField, ...]) -> Stratum:
    return tuple(
        cell.pre_app_desire if field == "pre_app_desire" else cell.support for field in fields
    )


# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
def _standardized_gap(
    selected: tuple[CohortCell, ...],
    target: tuple[CohortCell, ...],
    fields: tuple[StratumField, ...],
) -> Fraction:
    strata = {_stratum(cell, fields) for cell in target}
    target_total = _total(target)
    gap = Fraction()
    for stratum in strata:
        target_cells = tuple(cell for cell in target if _stratum(cell, fields) == stratum)
        selected_cells = tuple(cell for cell in selected if _stratum(cell, fields) == stratum)
        # @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
        target_share = _total(target_cells) / target_total
        gap += target_share * (
            _mean(selected_cells, app_user=True) - _mean(selected_cells, app_user=False)
        )
    return gap


# @spec SPEC-030#REQ-002 @adr ADR-008#DEC-002
def analyze(cohort: tuple[CohortCell, ...]) -> tuple[Comparison, ...]:
    """Calculate exact raw and initial-cohort-standardized comparisons."""

    comparisons: list[Comparison] = []
    for population in ("start_cohort", "formed_couple", "stayed_together"):
        selected = _population_cells(cohort, population)
        comparisons.append(
            Comparison(
                population=population,
                app_users=_total(selected, app_user=True),
                nonusers=_total(selected, app_user=False),
                raw_gap=_mean(selected, app_user=True) - _mean(selected, app_user=False),
                desire_adjusted_gap=_standardized_gap(selected, cohort, ("pre_app_desire",)),
                joint_adjusted_gap=_standardized_gap(
                    selected, cohort, ("pre_app_desire", "support")
                ),
            )
        )
    return tuple(comparisons)


# @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
def _report(comparisons: tuple[Comparison, ...]) -> dict[str, object]:
    null_recovered = all(row.joint_adjusted_gap == 0 for row in comparisons)
    rows: list[dict[str, object]] = []
    for comparison in comparisons:
        # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
        row = asdict(comparison)
        row["app_users"] = int(comparison.app_users)
        row["nonusers"] = int(comparison.nonusers)
        row["raw_gap_pp"] = float(comparison.raw_gap * 100)
        row["desire_adjusted_gap_pp"] = float(comparison.desire_adjusted_gap * 100)
        row["joint_adjusted_gap_pp"] = float(comparison.joint_adjusted_gap * 100)
        del row["raw_gap"]
        del row["desire_adjusted_gap"]
        del row["joint_adjusted_gap"]
        rows.append(row)
    return {"null_recovered": null_recovered, "comparisons": rows}


# @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
def main(*, stdout: TextIO | None = None) -> int:
    """Write the null diagnostic report and return its verification status."""

    report = _report(analyze(build_fixture()))
    json.dump(report, sys.stdout if stdout is None else stdout)
    if stdout is None:
        sys.stdout.write("\n")
    # @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
    return 0 if report["null_recovered"] else 1
