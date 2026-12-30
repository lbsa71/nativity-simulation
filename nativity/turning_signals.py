"""Fixed hypotheses applied to a lagged fertility profile."""

import csv
from pathlib import Path

# @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
type Macro = dict[int, tuple[float | None, float, float]]
type Factors = dict[str, float]
RULES = (
    "short",
    "age",
    "trend",
    "jobs",
    "growth",
    "prices",
    "economy",
    "prevention",
    "spacing",
    "spacing_up",
    "pandemic",
    "pandemic_drop",
    "events",
    "all",
    "reverse",
    "delay",
    "half",
    "trend_events",
    "trend_economy",
    "trend_all",
    # @spec SPEC-070#REQ-004 @adr ADR-044#DEC-004
    "direct",
    "trend_direct",
    "omit_spacing",
    "omit_prevention",
    "omit_pandemic",
    "direct_delay",
    "direct_reverse",
    # @spec SPEC-070#REQ-005 @adr ADR-044#DEC-005
    "benefit_now",
    "benefit_lag",
    "benefit_reverse",
)


def inputs(path: Path) -> Macro:
    # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
    with path.open(encoding="utf-8") as f:
        return {
            int(r["year"]): (
                float(r["unemployment"]) if r["unemployment"] else None,
                float(r["growth"]),
                float(r["inflation"]),
            )
            for r in csv.DictReader(f)
        }


def factors(year: int, data: Macro) -> Factors:
    # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
    u, g, p = data.get(year - 1, (None, 2, 0))
    earlier, _, q = data.get(year - 2, (None, 2, p))
    return dict(
        jobs=0 if u is None or earlier is None else clip(-0.02 * (u - earlier)),
        growth=clip(0.005 * (g - 2)),
        prices=clip(-0.005 * (p - q)),
        missing=float(u is None or earlier is None),
    )


def clip(x: float, limit: float = 0.04) -> float:
    # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
    return min(limit, max(-limit, x))


def signal(rule: str, y: int, age: int, k: int, f: Factors) -> float:
    # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
    # @spec SPEC-070#REQ-004 @adr ADR-044#DEC-004
    year = y - 2 if rule in ("delay", "direct_delay") else y
    prevention = (
        (-0.10 if age < 20 else -0.03 if age < 25 else 0.0) if year in (1975, 1976) else 0.0
    )
    spacing = 0.0
    if k >= 2:
        for reform in (1980, 1986):
            if 1 <= year - reform <= 3:
                spacing = 0.04
            elif 4 <= year - reform <= 6:
                spacing = -0.04
    pandemic = {2021: 0.03, 2022: -0.06, 2023: 0.03}.get(year, 0.0)
    events = prevention + spacing + pandemic
    jobs = f.get("jobs", 0) * (1 if k == 1 and age < 30 else 0.5)
    economy = clip(jobs + f.get("growth", 0) + f.get("prices", 0), 0.06)
    trend = f.get("trend", 0)
    both = events + economy
    # @spec SPEC-070#REQ-004 @adr ADR-044#DEC-004
    direct = prevention + max(0, spacing) + min(0, pandemic)
    # @spec SPEC-070#REQ-005 @adr ADR-044#DEC-005
    points = {1995: -10, 1996: -5, 1998: 5}
    response = 0.003 * points.get(y, 0)
    return {
        # @spec SPEC-070#REQ-004 @adr ADR-044#DEC-004
        "direct": direct,
        "trend_direct": trend + direct,
        "omit_spacing": trend + prevention + min(0, pandemic),
        "omit_prevention": trend + max(0, spacing) + min(0, pandemic),
        "omit_pandemic": trend + prevention + max(0, spacing),
        "direct_delay": trend + direct,
        "direct_reverse": trend - direct,
        # @spec SPEC-070#REQ-005 @adr ADR-044#DEC-005
        "benefit_now": trend + direct + response,
        "benefit_lag": trend + direct + 0.003 * points.get(y - 1, 0),
        "benefit_reverse": trend + direct - response,
        # @spec SPEC-070#REQ-002 @adr ADR-044#DEC-002
        "age": 0.0,
        "jobs": jobs,
        "growth": f.get("growth", 0),
        "prices": f.get("prices", 0),
        "economy": economy,
        "prevention": prevention,
        "spacing": spacing,
        "spacing_up": max(0, spacing),
        "pandemic": pandemic,
        "pandemic_drop": min(0, pandemic),
        "events": events,
        "all": both,
        "reverse": -both,
        "delay": both,
        "half": both / 2,
        "trend": trend,
        "trend_all": trend + both,
        "trend_events": trend + events,
        "trend_economy": trend + economy,
    }[rule]
