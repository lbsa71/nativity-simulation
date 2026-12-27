from collections import defaultdict
from dataclasses import dataclass, replace
from math import exp

from .inputs import FIRST_FERTILE_AGE, LAST_FERTILE_AGE, Conditions
from .population import FemaleState

FERTILE_AGES = range(FIRST_FERTILE_AGE, LAST_FERTILE_AGE + 1)


@dataclass(slots=True)
class AgeFertility:
    women: float = 0.0
    childless_women: float = 0.0
    one_child_women: float = 0.0
    partnered: float = 0.0
    desiring: float = 0.0
    joint_willing: float = 0.0
    intending: float = 0.0
    attempts: float = 0.0
    conceptions: float = 0.0
    planned_births: float = 0.0
    default_births: float = 0.0
    first_births: float = 0.0
    second_births: float = 0.0

    # @spec SPEC-001#REQ-001 @adr ADR-001#DEC-001
    @property
    def births(self) -> float:
        return self.planned_births + self.default_births

    @property
    def asfr(self) -> float:
        return self.births / self.women if self.women else 0.0


def reproduce(
    women: dict[FemaleState, float],
    period: Conditions,
) -> tuple[dict[FemaleState, float], dict[int, AgeFertility]]:
    """Split each state's expected count between annual transitions."""
    updated: dict[FemaleState, float] = defaultdict(float)
    stats = {age: AgeFertility() for age in FERTILE_AGES}
    for state, count in women.items():
        age = state.age
        if age not in stats:
            updated[state] += count
            continue

        if state.partnered:
            partner_probability = 1.0 - period.separation
        else:
            partner_probability = period.partner_formation * exp(-(((age - 27) / 13) ** 2))
        partnered = count * partner_probability

        parenthood_value = 0.75 - 0.67 * state.parity
        motivation = 0.9 if state.motivated else -0.9
        desire_probability = 1.0 / (
            1.0 + exp(period.childfree_value - parenthood_value - motivation)
        )
        joint_willing = partnered * desire_probability * 0.84
        timing_age = period.peak_timing_age + 1.75 * min(state.parity, 3)
        intending = joint_willing * 0.63 * exp(-(((age - timing_age) / 8) ** 2))
        attempts = 0.82 * intending
        conception_probability = 0.70 * exp(-(((age - 26) / 13) ** 2))
        conceives = attempts * conception_probability
        live_birth_probability = 0.86 - 0.010 * max(age - 31, 0)
        planned_births = conceives * live_birth_probability
        default_births = (
            (partnered - intending)
            * period.default_hazard
            * conception_probability
            * live_birth_probability
        )
        births = planned_births + default_births

        age_stats = stats[age]
        age_stats.women += count
        age_stats.partnered += partnered
        age_stats.desiring += count * desire_probability
        age_stats.joint_willing += joint_willing
        age_stats.intending += intending
        age_stats.attempts += attempts
        age_stats.conceptions += conceives
        age_stats.planned_births += planned_births
        age_stats.default_births += default_births
        if state.parity == 0:
            age_stats.childless_women += count
            age_stats.first_births += births
        elif state.parity == 1:
            age_stats.one_child_women += count
            age_stats.second_births += births

        updated[replace(state, partnered=False)] += count - partnered
        updated[replace(state, partnered=True)] += partnered - births
        if births > 0.0:
            updated[replace(state, parity=state.parity + 1, partnered=True)] += births

    return updated, stats
