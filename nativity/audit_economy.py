"""Rerun the standalone benchmarks. None of these are PEHD forecasts."""

from math import isfinite
from typing import Any

from . import housing_cost_audit as housing
from . import savings_validation as savings
from .backtest import Row
from .housing_costs import read_housing_reference
from .socioeconomic_validation import validate


def gap(
    metric: str,
    group: str,
    year: int,
    unit: str,
    predicted: float | None,
    observed: float | None,
    scope: str,
    margin: float | None = None,
) -> Row:
    # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
    if any(v is not None and not isfinite(v) for v in (predicted, observed, margin)):
        raise ValueError("Invalid benchmark")
    error = predicted - observed if predicted is not None and observed is not None else None
    return dict(
        metric=metric,
        group=group,
        year=year,
        unit=unit,
        predicted=predicted,
        observed=observed,
        error=error,
        scope=scope,
        margin=margin,
        inside_margin=abs(error) <= margin if error is not None and margin is not None else None,
    )


def labor(result: dict[str, Any]) -> list[Row]:
    # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
    rows = []
    for r in result["bas_cells"]:
        h = r["holdout"]
        label = f"{h['sex']}/{h['education'].value}"
        rows.append(
            gap(
                "education",
                label,
                h["year"],
                "pct",
                100 * r["education_prediction"],
                100 * h["population"] / h["sex_population"],
                "BAS",
            )
        )
        for key, p in r["predictions"].items():
            rows.append(
                gap(
                    "employment_" + key,
                    label,
                    h["year"],
                    "pct",
                    100 * p,
                    100 * h["employed"] / h["population"],
                    "BAS",
                )
            )
    for r in result["wage_cells"]:
        h = r["holdout"]
        rows.append(
            gap(
                "wage",
                f"{h['sex']}/{h['age']}",
                h["year"],
                "SEK/month",
                r["prediction_sek"],
                h["monthly_sek"],
                "SCB full time equivalent",
            )
        )
    return rows


def costs(result: dict[str, Any]) -> list[Row]:
    # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
    rows = []
    for key, r in result["room_audit_tsek_per_unit"].items():
        for metric, pred in (
            ("income", "simulated_income"),
            ("room", "correct_scale_and_cost_room"),
        ):
            rows.append(
                gap(
                    metric,
                    key,
                    2024,
                    "kSEK/unit",
                    r[pred],
                    r["observed_" + metric],
                    "proxy, given prices",
                    r["observed_" + metric + "_margin"],
                )
            )
    for r in result["housing_expenses_2024_sek_per_household"]:
        rows.append(
            gap(
                "housing",
                f"{r['group']}/{r['tenure']}",
                2024,
                "SEK/household",
                r["new_simulated_sek"],
                r["observed_sek"],
                "proxy, given prices",
                r["observed_margin_sek"],
            )
        )
    for r in result["cost_profile_holdout_2024"]["cells"]:
        key = "/".join(r[k] for k in ("region", "tenure", "size", "measure"))
        rows.append(
            gap(
                r["series"],
                key,
                2024,
                "SEK/year",
                r["prediction_sek"],
                r["observed_sek"],
                "SCB pooled" if r["pooled_training_component"] else "SCB",
                r["observed_margin_sek"],
            )
        )
    for r in result["modeled_joint_costs_2024"]:
        key = "/".join(r[k] for k in ("region", "tenure", "rooms"))
        rows.append(
            gap(
                "joint_cost",
                key,
                2024,
                "SEK/year",
                r["estimated_sek"],
                None,
                "no joint observation",
            )
        )
    for r in result["price_holdout_stratified"]["rows"]:
        for name in ("model_price", "level_forecast", "growth_forecast"):
            rows.append(
                gap(
                    name,
                    r["municipality"],
                    r["year"],
                    "SEK",
                    r[name],
                    r["observed"],
                    "city small houses",
                )
            )
    return rows


def economy() -> list[Row]:
    # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
    rows = labor(validate())
    savings.verify_tariffs()
    with (
        savings._REFERENCE.open(encoding="utf-8") as f,
        housing._HOUSING_REFERENCE.open(encoding="utf-8") as g,
    ):
        data = savings.read_reference(f)
        expenses = read_housing_reference(g)
    rows.extend(costs(housing.audit(data, expenses)))
    # @spec SPEC-074#REQ-004 @adr ADR-048#DEC-004
    playback = {
        city: savings.run_city(
            data,
            city,
            savings.Scenario(),
            observed={
                year: int(data["sales", city, year, "mean_sek"]) for year in savings._HOLDOUT
            },
        )
        for city in savings._CITIES
    }
    credit: dict[str, Any] = savings._mortgage_comparison(data, playback)
    for k, unit in (("median_mortgage_sek", "SEK"), ("mean_ltv_pct", "pct")):
        rows.append(
            gap(
                k,
                "three cities / SE",
                2024,
                unit,
                credit["simulated_" + k],
                credit["observed_" + k],
                f"FI proxy, given prices, n={credit['simulated_mortgages']}",
            )
        )
    return rows
