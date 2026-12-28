import json
import unittest
from dataclasses import replace
from decimal import Decimal
from io import StringIO

from nativity.savings_market import Balance
from nativity.savings_validation import (
    Conditions,
    Family,
    Reference,
    Scenario,
    _budget_comparison,
    _constraint,
    _household_output,
    _housing_holdout,
    annual_budget,
    childcare_fee,
    matched_families,
    read_reference,
    report,
    run_city,
    verify_tariffs,
)


class SavingsValidationTests(unittest.TestCase):
    @staticmethod
    def reference() -> Reference:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        data: Reference = {}
        for year in range(2019, 2026):
            data["cpi", "SE", year, "index"] = Decimal(100)
            data["wage", "2", year, "monthly_sek"] = Decimal(38_000)
            data["wage", "1", year, "monthly_sek"] = Decimal(45_000)
            data["rate", "SE", year, "new_pct"] = Decimal("2.50")
            data["rate", "SE", year, "stock_pct"] = Decimal("2.50")
        for city in ("0180", "1480", "1280"):
            for year in range(2015, 2026):
                data["sales", city, year, "mean_sek"] = Decimal(2_000_000 + (year - 2019) * 50_000)
                data["sales", city, year, "count"] = Decimal(100)
        for group in ("SBUB64", "SBMB1", "SBMB2", "SBMB3+"):
            for metric, value in {
                "income": 310,
                "income_error": 20,
                "room": 230,
                "room_error": 15,
                "persons": 1000,
                "persons_error": 50,
            }.items():
                data["budget", group, 2024, metric] = Decimal(value)
        data["mortgage", "SE", 2024, "median_sek"] = Decimal(1_865_000)
        data["mortgage", "SE", 2024, "mean_ltv_pct"] = Decimal(69)
        return data

    def test_full_charge_fee_uses_rank_and_public_rounding(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        self.assertEqual(childcare_fee(80_000, ("preschool",) * 4), 3376)
        self.assertEqual(childcare_fee(80_000, ("school",) * 4), 2251)
        self.assertEqual(childcare_fee(40_000, ("preschool", "school", "school")), 2000)
        self.assertEqual(
            verify_tariffs(),
            [
                {
                    "municipality": municipality,
                    "year": 2024,
                    "maximum_sek": {
                        "preschool": [1688, 1125, 563, 0],
                        "school": [1125, 563, 563, 0],
                    },
                }
                for municipality in ("Uppsala", "Arboga")
            ],
        )

    def test_matched_histories_and_twins_share_one_leave_schedule(self) -> None:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        conditions = Conditions(2024, 38000, 45000, Decimal("1"), Decimal("0.04"), Decimal("0.04"))
        families = matched_families()
        self.assertEqual([len(family.births) for family in families], [0, 1, 2, 3, 4, 5, 7])
        self.assertEqual(len(matched_families(6)[-1].births), 6)
        single = annual_budget(Family("single", ((2024, 7),)), 2024, conditions)
        twins = annual_budget(Family("twins", ((2024, 7), (2024, 7))), 2024, conditions)
        self.assertEqual(single.forgone_wages, twins.forgone_wages)
        self.assertEqual(single.parental_compensation, twins.parental_compensation)
        self.assertGreater(twins.child_expenses, single.child_expenses)
        self.assertGreater(twins.child_allowance, single.child_allowance)
        self.assertEqual(Family("older", ((2006, 12),)).children_at(2024, 12), 0)

    def test_held_out_prices_only_change_the_observed_price_run(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        data = self.reference()
        city = "0180"
        changed = data | {("sales", city, 2020, "mean_sek"): Decimal(5_000_000)}
        first = run_city(data, city, Scenario(), end=2021)
        second = run_city(changed, city, Scenario(), end=2021)
        self.assertEqual(first, second)
        low = run_city(data, city, Scenario(), observed={2020: 2_000_000}, end=2020)
        high = run_city(changed, city, Scenario(), observed={2020: 5_000_000}, end=2020)
        self.assertLess(low.paths["0"][0].deposit_required, high.paths["0"][0].deposit_required)
        self.assertEqual(high.paths["0"][0].price_constraint, "deposit")
        self.assertEqual(
            _constraint(Balance(cash=200_000), 900_000, 187_500, 150_000, Decimal("0.15")), "credit"
        )
        self.assertEqual(first.paths["2"][1].account.opening, first.paths["2"][0].closing)

    def test_matched_output_keeps_openings_and_birth_and_residence_counts(self) -> None:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        data = self.reference()
        outcome = run_city(data, "0180", Scenario(listings=0), end=2038)
        paths = outcome.paths
        output = json.loads(json.dumps(_household_output(outcome)))
        self.assertEqual(list(output), ["0", "1", "2", "3", "4", "5", "6+"])
        for name, count in zip(output, (0, 1, 2, 3, 4, 5, 7), strict=True):
            path = output[name]
            first, final = path["yearly"][0], path["yearly"][-1]
            self.assertEqual(first["account"]["opening"]["cash"], 150_000)
            self.assertEqual(final["parity"], count)
            self.assertEqual(final["children_at_home"], max(0, count - 1))
            self.assertEqual(
                path["summary"]["cumulative_cash_flow_2024_sek"],
                sum(row["cash_flow_before_purchase"] for row in path["yearly"]),
            )
        self.assertEqual(output["0"]["yearly"][0]["remaining_gross_leave_loss"], 0)
        parent = output["1"]["yearly"][0]
        flows = parent["account"]["budget"]
        for field in (
            "child_allowance",
            "parental_compensation",
            "taxes",
            "child_expenses",
            "other_consumption",
        ):
            self.assertGreater(flows[field], 0)
        self.assertGreater(output["1"]["yearly"][1]["account"]["budget"]["childcare"], 0)
        self.assertGreater(parent["remaining_gross_leave_loss"], 0)
        self.assertEqual(
            output["3"]["yearly"][2]["account"]["budget"]["scheduled_wages"],
            output["0"]["yearly"][2]["account"]["budget"]["scheduled_wages"],
        )
        self.assertLess(paths["6+"][-1].closing.cash, paths["0"][-1].closing.cash)

    def test_market_boundaries_and_post_purchase_budget_feedback(self) -> None:
        # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
        data = self.reference()
        case = Scenario(listings=60)
        endogenous = run_city(data, "0180", case, end=2021)
        observed = {year: price for year, price in endogenous.price.items() if price is not None}
        replay = run_city(data, "0180", case, observed=observed, end=2021)
        self.assertEqual(replay.paths, endogenous.paths)
        self.assertEqual(replay.transactions, endogenous.transactions)
        changed_only_goteborg = data | {("sales", "1480", 2019, "mean_sek"): Decimal(4_000_000)}
        self.assertEqual(endogenous, run_city(changed_only_goteborg, "0180", case, end=2021))
        elsewhere = run_city(changed_only_goteborg, "1480", case, end=2021)
        self.assertNotEqual(endogenous.price, elsewhere.price)
        first, second = endogenous.paths["0"]
        self.assertGreater(first.deposit_paid, 0)
        self.assertEqual(first.closing.cash, first.account.closing.cash - first.deposit_paid)
        self.assertEqual(second.account.opening.mortgage, first.quote - first.deposit_paid)
        self.assertGreater(second.account.interest, 0)
        self.assertGreater(second.account.amortization, 0)
        self.assertLess(second.account.housing_running_cost, first.account.housing_running_cost)
        serialized = json.loads(json.dumps(_household_output(endogenous)))["0"]["yearly"]
        self.assertIn("0", endogenous.allocation[2020])
        self.assertEqual(endogenous.allocation, replay.allocation)
        self.assertEqual(serialized[0]["rent_sek"], 12 * 14_000)
        self.assertEqual(serialized[0]["owner_running_cost_sek"], 0)
        self.assertEqual(serialized[1]["rent_sek"], 0)
        self.assertEqual(serialized[1]["owner_running_cost_sek"], 12 * 4500)
        self.assertEqual(serialized[0]["price_constraint"], "affordable")
        self.assertEqual(serialized[1]["price_constraint"], "owner")
        for result, original in zip(serialized, (first, second), strict=True):
            self.assertEqual(
                result["account"]["budget"]["paid_wages"], original.account.budget.paid_wages
            )
            self.assertEqual(
                result["account"]["housing_running_cost"], original.account.housing_running_cost
            )
            self.assertEqual(result["equity"], result["quote"] - result["closing"]["mortgage"])

    def test_comparison_reports_all_price_cells_and_budget_uncertainty(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        data = self.reference()
        data["sales", "0180", 2020, "mean_sek"] = Decimal(8_200_000)
        data["sales", "0180", 2021, "mean_sek"] = Decimal(700_000)
        cities = {
            city: run_city(data, city, Scenario(listings=60), end=2025)
            for city in ("0180", "1480", "1280")
        }
        report = json.loads(json.dumps(_housing_holdout(data, cities)))
        self.assertEqual(report["coverage"], [18, 18])
        for row in report["rows"]:
            self.assertEqual(row["level_forecast"], 2_000_000)
            self.assertAlmostEqual(
                row["growth_forecast"],
                2_000_000 * (2_000_000 / 1_800_000) ** ((row["year"] - 2019) / 4),
            )
            self.assertEqual(row["model_error"], row["model_price"] - row["observed"])
            self.assertAlmostEqual(
                row["model_error_pct"], 100 * row["model_error"] / row["observed"]
            )
        self.assertLess(report["rows"][0]["model_error_pct"], 0)
        self.assertGreater(report["rows"][1]["model_error_pct"], 0)
        for name in ("model", "level", "growth"):
            expected = (
                sum(abs(row[f"{name}_error"]) / row["observed"] for row in report["rows"])
                * 100
                / 18
            )
            self.assertAlmostEqual(report["mape_common_cells"][name], expected)
        budget = json.loads(json.dumps(_budget_comparison(data, cities)))
        self.assertEqual(list(budget), ["SBUB64", "SBMB1", "SBMB2", "SBMB3+"])
        for row in budget.values():
            self.assertEqual(row["swedish_observed_persons_error"], 50)
            self.assertEqual(row["income"]["published_margin_tsek"], 20)
            self.assertEqual(row["room"]["observed_tsek_per_unit"], 230)
            self.assertEqual(row["room"]["published_margin_tsek"], 15)
            self.assertAlmostEqual(
                row["room"]["error_tsek_per_unit"], row["room"]["simulated_tsek_per_unit"] - 230
            )

    def test_report_explicitly_marks_unobserved_savings_and_credit_paths(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        outcome = json.loads(json.dumps(report(self.reference())))
        limits = outcome["evidence_limits"]
        self.assertEqual(limits["published_budget_groups"], ["0", "1", "2", "3+"])
        self.assertFalse(limits["saving_paths_by_exact_parity_observed"])
        self.assertFalse(limits["mortgage_access_by_exact_parity_observed"])
        self.assertEqual(outcome["assumptions"]["preschool_placement_age_months"], [12, 71])
        self.assertEqual(
            outcome["assumptions"]["weekday_lunch_removed_from_home_food_from_age_months"], 12
        )
        self.assertEqual(outcome["assumptions"]["opening_cash_2024_sek"], 150_000)
        self.assertEqual(
            outcome["assumptions"]["annual_new_background_households_per_municipality"], 12
        )
        self.assertEqual(outcome["assumptions"]["credit"]["deposit_share"], "0.15")
        self.assertIn("0", outcome["endogenous_paths"]["0180"])
        self.assertEqual(len(outcome["endogenous_allocation"]["0180"]["2020"]), 4)

    def test_reference_parser_keeps_national_drivers_and_local_sales_distinct(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        source = self.reference()
        header = "series,group,year,measure,value\n"
        fixture = header + "".join(
            f"{','.join(map(str, key))},{value}\n" for key, value in source.items()
        )
        self.assertEqual(read_reference(StringIO(fixture)), source)
        for invalid in (
            fixture.replace("cpi,SE,2020,index", "cpi,0180,2020,index"),
            fixture.replace("sales,0180,2020,mean_sek", "sales,SE,2020,mean_sek"),
            fixture.replace("cpi,SE,2020,index", "cpi,SE,2020,mean_sek"),
        ):
            with self.assertRaisesRegex(ValueError, "unexpected"):
                read_reference(StringIO(invalid))

    def test_openings_are_equal_in_2024_kronor_across_different_cpi_scales(self) -> None:
        # @spec SPEC-036#REQ-001 @adr ADR-013#DEC-001
        data = self.reference()
        for cpi, expected in ((80, 120_000), (120, 180_000)):
            adjusted = data | {("cpi", "SE", 2020, "index"): Decimal(cpi)}
            year = run_city(adjusted, "0180", Scenario(listings=0), end=2020)
            for path in year.paths.values():
                self.assertEqual(path[0].account.opening.cash, expected)
                self.assertEqual(path[0].account.opening.cash / path[0].price_scale, 150_000)

    def test_multiyear_quote_is_not_reported_as_a_no_sale_transaction(self) -> None:
        # @spec SPEC-036#REQ-002 @adr ADR-013#DEC-002
        data = self.reference()
        run = run_city(data, "0180", Scenario(listings=0), end=2025)
        self.assertEqual([row.quote for row in run.paths["0"]], [2_000_000] * 6)
        self.assertEqual(list(run.price.values()), [None] * 6)
        self.assertEqual(list(run.transactions.values()), [0] * 6)
        output = json.loads(json.dumps(_housing_holdout(data, {"0180": run})))
        self.assertEqual(output["coverage"], [0, 6])
        self.assertIsNone(output["mape_common_cells"]["model"])

    def test_budget_medians_pool_families_on_person_basis(self) -> None:
        # @spec SPEC-036#REQ-003 @adr ADR-013#DEC-003
        data = self.reference()
        city = run_city(data, "0180", Scenario(), end=2024)
        data_cells = [
            (0, 365.0, 235.0),
            (1, 352.0, 252.0),
            (2, 340.0, 240.0),
            (3, 425.0, 390.0),
            (5, 280.0, 185.0),
        ]
        city = replace(city, scb_budget_cells=data_cells)
        output = json.loads(json.dumps(_budget_comparison(data, {"0180": city})))
        tail = output["SBMB3+"]
        self.assertEqual(tail["synthetic_persons"], 12)
        self.assertEqual(tail["income"]["simulated_tsek_per_unit"], 280.0)
        self.assertEqual(tail["room"]["simulated_tsek_per_unit"], 185.0)
        self.assertEqual(tail["income"]["error_tsek_per_unit"], -30.0)
