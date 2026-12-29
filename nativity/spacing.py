"""Time since maternal delivery. Cohorts start with a live baby, not a new attempt."""

from dataclasses import dataclass, field
from math import ceil

# @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
KEYS = ("second", "third", "fourth_plus")


def eligible_offset(
    rule: dict[str, float], prior: int, last: float, now: float, offset: float
) -> float:
    # @spec SPEC-062#REQ-001 @adr ADR-036#DEC-001
    if not prior:
        return offset
    months = rule.get(KEYS[min(prior, 3) - 1], 6.0)
    return max(offset, last + months / 12 - now)


def quantile(gaps: list[int | None], fraction: float) -> int | None:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    completed = sorted(g for g in gaps if g is not None)
    rank = ceil(len(gaps) * fraction)
    return completed[rank - 1] if 0 < rank <= len(completed) else None


@dataclass
class Spell:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    start: float
    next_at: float | None = None
    first_try: float | None = None

    def months(self, at: float | None) -> int | None:
        # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
        if at is None or at > self.start + 8 + 1e-10:
            return None
        return ceil((at - self.start) * 12 - 1e-8)


@dataclass
class Spells:
    # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
    current: dict[int, Spell] = field(default_factory=dict)
    groups: list[list[Spell]] = field(default_factory=lambda: [[], [], []])

    def birth(self, pid: int, prior: int, count: int, at: float) -> None:
        # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
        for i in range(count):
            previous = self.current.pop(pid, None)
            if previous is not None:
                previous.next_at = at
            if 2012 <= at < 2017:
                spell = Spell(at)
                self.groups[min(prior + i, 2)].append(spell)
                self.current[pid] = spell

    def attempt(self, pid: int, at: float) -> None:
        # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
        spell = self.current.get(pid)
        if spell is not None and spell.first_try is None:
            spell.first_try = at

    def summary(self) -> list[dict[str, int | None]]:
        # @spec SPEC-062#REQ-002 @adr ADR-036#DEC-002
        rows = []
        for i, spells in enumerate(self.groups, 1):
            gaps = [s.months(s.next_at) for s in spells]
            attempts = [s.months(s.first_try) for s in spells]
            early = [s for s in spells if s.start < 2014]
            row: dict[str, int | None] = dict(
                prior=i,
                n=len(spells),
                early_n=len(early),
                early_next=sum(s.next_at is not None and s.next_at < 2017 for s in early),
                q25=quantile(gaps, 0.25),
                q50=quantile(gaps, 0.5),
            )
            for m in (0, 24, 36, 48, 60, 72, 96):
                row[f"m{m}"] = sum(g is not None and g <= m for g in gaps)
            for m in (12, 24, 36):
                row[f"try{m}"] = sum(a is not None and a <= m for a in attempts)
            rows.append(row)
        return rows
