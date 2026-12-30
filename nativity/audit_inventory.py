"""Keep distinct what is set, measured, inferred or still synthetic."""

import json
from dataclasses import asdict

from .age_model import DEFAULTS
from .backtest import Row
from .flow import FLOWS
from .flow_graph import EDGES, NAMES
from .flow_people import FAMILY, MOTIVES, STOPPING, Config
from .spacing import KEYS

# @spec SPEC-074#REQ-001 @adr ADR-048#DEC-001
SWEDEN = {
    "input": {
        "opening_age_sex": "swedish69.csv",
        "gross_migration": "swedish69.csv",
        "opening_parity": "SWEexposRRpac 2015 + synthetic spacing",
        "couple_proxy": "conditions73.csv paired / eligible",
        "all_couples": "conditions73.csv all_pairs / known",
        "employment": "conditions73.csv employment_f and employment_m",
        "income": "conditions73.csv income",
        "price_index": "conditions73.csv price",
        "new_loans": "mortgage73.csv",
        "outstanding": "mortgage73.csv",
        "sales_volume": "sales73.csv sales / normal",
        "sale_days": "sales73.csv days and previous",
        "tenure": "sales73.csv share",
        "price_by_vintage": "sales73.csv recent and older",
    },
    "estimated": {
        "entry_schedule": "factors73.csv base",
        "sibling_schedule": "sibling_risk.calibrate 2011-15",
        "tempo": "SWEmabRRbo 2005-15",
        "death_baseline": "mortality_trend.fit 2011-15",
        "mortality_trend": "mortality_trend.fit 2001-05 vs 2011-15",
        "birth_sex": "chance_path.step previous simulated share after 2015",
    },
    "assumption": {
        "partner_exponent": "1",
        "employment_exponent": "1",
        "housing_exponent": "0.5",
        "lag_years": "1",
        "interval_weight": "3",
        "second_preferred_years": "2-4",
        "later_preferred_years": "3-6",
        "death_pulse_2020": "1.1",
        "mortgage_years": "30",
        "sale_dependency": "0.25 or 1",
        "sale_vintages": "equal shares within 1-3 or 5-7 years",
        "sale_delay": "change in median / 365",
    },
    "outcome": {
        "births_by_order_age": "births74.csv",
        "mortality_population_sex": "population74.csv",
        "births_by_sex": "population74.csv",
    },
    "proxy": {
        "parity_composition": "overview74.csv p_0 through p_4",
        "opening_pools": "births74.csv prior and current",
    },
    "gap": {
        "union_entry": "new unions among singles and relationship duration",
        "stable_work": "both partners and spell lengths",
        "listings_sold": "unique listings and withdrawn properties",
        "loss_aversion": "matched purchase, equity, exit and subsequent birth",
        "saving": "longitudinal wealth by parity",
        "permanent_childlessness": "follow cohorts to completion",
    },
}


def inventory() -> list[Row]:
    # @spec SPEC-074#REQ-001 @adr ADR-048#DEC-001
    out: list[Row] = []
    for role, items in SWEDEN.items():
        for key, detail in items.items():
            out.append(dict(group="sweden", key=key, value=detail, role=role, source="ADR-047"))
    # @spec SPEC-074#REQ-001 @adr ADR-048#DEC-001
    config = asdict(Config())
    for k, v in config.items():
        out.append(
            dict(
                group="config",
                key=k,
                value=json.dumps(v, sort_keys=True),
                role="setting",
                source="flow_people.Config",
            )
        )
    for name, group, role in (
        ("rates", config["rates"], "assumption"),
        ("motives", config["motives"], "assumption"),
        ("family", FAMILY, "optional"),
        ("stopping", STOPPING, "optional"),
        ("edge", EDGES, "assumption"),
    ):
        for k, v in group.items():
            source = (
                "flow_graph.EDGES"
                if name == "edge"
                else MOTIVES[k]
                if name == "motives"
                else "flow_people"
            )
            out.append(dict(group=name, key=k, value=v, role=role, source=source))
    # @spec SPEC-074#REQ-005 @adr ADR-048#DEC-005
    for label, params, origin in (
        ("age_model", DEFAULTS, "age_model.options"),
        ("sibling_wait_months", dict.fromkeys(KEYS, 6.0), "spacing.eligible_offset"),
        ("parity_hazards", dict.fromkeys(("0", "1", "2", "3+"), "scenario"), "flow_people.Config"),
        (
            "fecundability",
            dict.fromkeys(("individual", "extra_individual", "pair"), 0.0),
            "fecundability.score",
        ),
        ("waiting_response", {"pause": 0.0, "split": 1.0}, "flow_events.World"),
    ):
        for k, setting in params.items():
            out.append(dict(group=label, key=k, value=setting, role="optional", source=origin))
    # @spec SPEC-074#REQ-001 @adr ADR-048#DEC-001
    for group, nodes in NAMES.items():
        for key, description in nodes.items():
            out.append(
                dict(
                    group="node",
                    key=f"{group}.{key}",
                    value=description,
                    role="synthetic",
                    source="flow_graph.NAMES",
                )
            )
    for flow in FLOWS:
        out.append(
            dict(group="flow", key=flow, value="", role="unscored_individual", source="flow.FLOWS")
        )
    return out
