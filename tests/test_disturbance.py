import unittest

from nativity.disturbance import adjust, exposure
from nativity.flow_people import Config
from nativity.pyramid import bins, reference


class ExternalTests(unittest.TestCase):
    def test_calendar(self) -> None:
        # @spec SPEC-049#REQ-001 @adr ADR-023#DEC-001
        wave = dict(name="wave", start=2024, end=2025, immigrate=3, emigrate=2)
        risk = dict(name="risk", start=2024.5, end=2026, sex="F", min_age=70, emigrate=0.5, die=2)
        settings = Config(ticks=4, shocks=[wave, risk])
        self.assertEqual(
            exposure(settings.shocks, 2024.5, 72, True), dict(immigrate=3, emigrate=1, die=2)
        )
        self.assertEqual(
            exposure(settings.shocks, 2024.5, 72, False), dict(immigrate=3, emigrate=2)
        )
        self.assertEqual(exposure(settings.shocks, 2025, 69, True), {})
        self.assertEqual(exposure(settings.shocks, 2026, 92, True), {})
        self.assertAlmostEqual(adjust(0.1, 2), 0.19)
        self.assertEqual(adjust(1, 0), 0)
        for bad in (dict(end=2024), dict(start=2024.1), dict(die=-1), dict(sex="F"), dict(other=1)):
            with self.assertRaises(ValueError):
                Config(ticks=4, shocks=[wave | bad])

    def test_age_bands(self) -> None:
        # @spec SPEC-049#REQ-002 @adr ADR-023#DEC-002
        data = bins([(0, 0, 3), (1, 5, 4), (1, 100, 2), (1, 109, 1)])
        self.assertEqual(len(data), 42)
        self.assertEqual((data[0], data[3], data[41]), (3, 4, 3))
        self.assertEqual(sum(data), 10)
        self.assertEqual(reference(data, 12)["residual"], -2)
