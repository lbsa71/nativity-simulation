"""Executable research diagrams. Values are synthetic signals in [0, 1]."""

from collections.abc import Mapping
from math import expm1, isfinite

# @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
NAMES = {
    # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
    "norm": {
        "A": "local exposure to adults without children",
        "B": "visible examples of fulfilling lives without children",
        "C": "acceptance of remaining childfree",
        "D": "affirmative language and shared identity",
        "E": "appeal of choosing a childfree life",
        "F": "social threshold for a first child",
        "G": "activities without children",
        "H": "perceived opportunity cost of parenting",
        "I": "parenting expectations",
        "J": "pressure to justify having children",
        "K": "perceived need for reasons to try",
        "L": "pressure to justify having no children",
        "P": "social reward for parenthood",
        "R": "social reward for remaining childfree",
        "S": "social threshold for another child",
        "T": "pressure to give a child a sibling",
    },
    "place": {
        "P": "active seekers",
        "O": "perceived alternatives",
        "Q": "commitment delay",
        "U": "restarts",
        "M": "mutual matches",
        "W": "waiting before trying",
        "H": "dual income without children",
        "K": "bidding capacity",
        "L": "housing price",
        "D": "fixed obligations",
        "C": "commute",
        "T": "time pressure",
        "N": "few nearby parents",
        "J": "late working hours",
        "V": "lack of backup care",
        "G": "capability gap",
        "S": "stopping",
        "Y": "delayed first birth",
        "X": "short sibling window",
        "F": "small families",
        "A": "visible investment",
        "Z": "affluent examples",
        "I": "minimum standard",
        "R": "few adult siblings",
        "B": "liquid buffer",
        "E": "spare childcare capacity",
    },
    "wish": {
        "A": "child welfare salience",
        "B": "parenting ideal",
        "C": "emotional investment",
        "D": "time and money demands",
        "E": "fear of failing",
        "F": "longing",
        "G": "avoidance",
        "H": "ambivalence",
        "I": "postponement",
        "J": "fewer children",
        "K": "resources per child",
        "L": "perceived normal standard",
        "M": "little exposure to large families",
        "N": "low confidence",
    },
    "birth": {
        "R": "preconception fear",
        "U": "pregnancy avoidance",
        "F": "antenatal fear",
        "K": "operative delivery pressure",
        "B": "pain relief demand",
        "H": "home preference",
        "D": "distance to care",
        "T": "transfer pressure",
        "V": "adverse experience",
        "N": "obstacles to subsequent child",
    },
}

# Relative changes per unit above the neutral 0.5. Zero severs an edge.
# @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
LINKS = {
    # @spec SPEC-039#REQ-001 @adr ADR-015#DEC-004
    "norm": {
        "A>B": 0.6,
        "B>C": 0.6,
        "C>D": 0.5,
        "D>B": 0.3,
        "D>R": 0.5,
        "R>E": 0.6,
        "E>F": 0.5,
        "C>L": -0.5,
        "L>F": -0.4,
        "A>G": 0.6,
        "G>H": 0.5,
        "H>F": 0.4,
        "H>S": 0.4,
        "I>H": 0.4,
        "I>J": 0.4,
        "D>J": 0.3,
        "J>K": 0.6,
        "K>F": 0.5,
        "K>S": 0.5,
        "P>F": -0.4,
        "P>S": -0.4,
        "T>S": -0.4,
    },
    "place": {
        "P>O": 0.6,
        "O>Q": 0.5,
        "Q>U": 0.4,
        "U>P": 0.4,
        "P>M": 0.4,
        "M>P": -0.4,
        "Q>W": 0.4,
        "W>H": 0.5,
        "H>K": 0.6,
        "K>L": 0.5,
        "L>D": 0.5,
        "H>D": 0.3,
        "D>W": 0.4,
        "L>C": 0.5,
        "C>T": 0.4,
        "W>N": 0.5,
        "N>J": 0.5,
        "J>T": 0.3,
        "N>V": 0.4,
        "V>T": 0.3,
        "T>G": 0.5,
        "G>W": 0.4,
        "G>S": 0.6,
        "W>Y": 0.6,
        "Y>X": 0.7,
        "X>F": 0.5,
        "S>F": 0.4,
        "F>A": 0.6,
        "F>Z": 0.4,
        "Z>I": 0.4,
        "A>I": 0.5,
        "I>G": 0.4,
        "F>R": 0.7,
        "R>V": 0.4,
        "H>B": 0.6,
        "B>W": -0.4,
        "W>E": 0.4,
        "E>T": -0.4,
    },
    "wish": {
        "A>B": 0.5,
        "B>C": 0.6,
        "B>D": 0.5,
        "B>E": 0.4,
        "C>F": 0.6,
        "D>G": 0.45,
        "E>G": 0.45,
        "F>H": 1.0,
        "G>H": 1.0,
        "H>I": 0.5,
        "I>J": 0.6,
        "J>K": 0.5,
        "K>L": 0.5,
        "L>B": 0.4,
        "J>M": 0.5,
        "M>N": 0.5,
        "N>E": 0.5,
    },
    "birth": {
        "R>U": 0.7,
        "R>F": 0.7,
        "F>K": 0.4,
        "F>B": 0.5,
        "F>H": -0.25,
        "H>T": 0.4,
        "D>T": 0.5,
        "K>V": 0.35,
        "B>V": -0.2,
        "T>V": 0.3,
        "V>R": 0.7,
        "V>N": 0.35,
        "K>N": 0.2,
        "U>N": 0.4,
    },
}
EDGES = {f"{g}.{k}": v for g, links in LINKS.items() for k, v in links.items()}
type Signals = dict[str, float]


def bounded(x: float) -> float:
    return min(1.0, max(0.0, x))


def validate(values: Mapping[str, float], allowed: set[str], low: float, high: float) -> None:
    # @spec SPEC-038#REQ-003 @adr ADR-015#DEC-003
    if not isinstance(values, dict):
        raise ValueError("expected an object of numeric settings")
    for k, v in values.items():
        if (
            k not in allowed
            or type(v) not in (int, float)
            or not isfinite(v)
            or not low <= v <= high
        ):
            raise ValueError(f"unknown or invalid control {k}={v}")


class Network:
    def __init__(self, weights: Signals | None = None, fixed: Signals | None = None):
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        weights = {} if weights is None else weights
        fixed = {} if fixed is None else fixed
        validate(weights, set(EDGES), -5, 5)
        validate(fixed, {f"{g}.{k}" for g in NAMES for k in NAMES[g]}, 0, 1)
        self.weights = EDGES | weights
        self.clamps = {
            g: {k.split(".")[1]: v for k, v in fixed.items() if k.startswith(g + ".")}
            for g in NAMES
        }
        self.links = {
            g: [(k[0], k[2], self.weights[f"{g}.{k}"]) for k in links] for g, links in LINKS.items()
        }

    def start(self, group: str) -> Signals:
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        return dict.fromkeys(NAMES[group], 0.5) | self.clamps[group]

    def step(self, group: str, old: Signals, drives: Signals, dt: float) -> Signals:
        """Read only last tick. Inputs replace neutral baselines, clamps override outputs."""
        # @spec SPEC-038#REQ-001 @adr ADR-015#DEC-001
        targets = dict.fromkeys(old, 0.5) | drives
        for src, dst, w in self.links[group]:
            if group == "wish" and dst == "H":
                continue
            targets[dst] += (old[src] - 0.5) * w
        if group == "wish":
            # Joint strength, keeping indifference separate from ambivalence.
            targets["H"] = bounded(0.5 + self.weights["wish.F>H"] * (old["F"] - 0.5)) * bounded(
                0.5 + self.weights["wish.G>H"] * (old["G"] - 0.5)
            )
        speed = -expm1(-dt * (4 if group == "birth" else 1))
        new = {k: v + speed * (bounded(targets[k]) - v) for k, v in old.items()}
        if group == "place":
            # Adult kin change gradually across generations.
            new["R"] = old["R"] - expm1(-dt / 25) * (bounded(targets["R"]) - old["R"])
        return new | self.clamps[group]
