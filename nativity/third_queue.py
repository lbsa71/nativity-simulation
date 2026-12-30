"""Separate third births deferred to a fixed year from permanent stops."""

from collections import defaultdict

from .chance_path import Draw


class Queue:
    def __init__(self, shares: dict[int, float], wait: int, release: float, select: Draw):
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        if wait < 1 or not all(0 <= x <= 1 for x in (*shares.values(), release)):
            raise ValueError("Invalid disruption")
        self.shares = shares
        self.wait = wait
        self.release = release
        self.select = select
        self.pending: dict[tuple[int, int, int], dict[int, int]] = {}
        self.stats: dict[tuple[int, str], int] = defaultdict(int)

    def draw(self, y: int, a: int, d: int, n: int, p: float, draw: Draw) -> int:
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        booked = self.pending.pop((y, a, d), {})
        share = self.shares.get(y, 0.0)
        if not booked and not share:
            return draw(n, p) if n else 0
        available = n
        returned = 0
        carry: dict[int, int] = defaultdict(int)
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        # Reserve due births first. A zero due year denotes a permanent stop.
        for due, count in sorted(booked.items(), key=lambda item: item[0] or 9999):
            retained = min(available, count)
            available -= retained
            self.stats[y, "exit"] += count - retained
            if due == y:
                returned += retained
            else:
                carry[due] += retained
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        ordinary = draw(available, p) if available else 0
        diverted = self.select(ordinary, share) if ordinary and share else 0
        waiting = (
            self.select(diverted, self.release)
            if 0 < self.release < 1 and diverted
            else int(diverted * self.release)
        )
        carry[y + self.wait] += waiting
        carry[0] += diverted - waiting
        self.stats[y, "new_wait"] += waiting
        self.stats[y, "new_stop"] += diverted - waiting
        self.stats[y, "returned"] += returned
        # @spec SPEC-077#REQ-002 @adr ADR-051#DEC-002
        for due, count in carry.items():
            if not count:
                continue
            if a == 55:
                self.stats[y, "exit"] += count
                continue
            slot = self.pending.setdefault((y + 1, a + 1, min(7, d + 1)), {})
            slot[due] = slot.get(due, 0) + count
            self.stats[y, "waiting" if due else "stopped"] += count
        return returned + ordinary - diverted
