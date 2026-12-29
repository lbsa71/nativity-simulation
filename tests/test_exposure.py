import unittest

from nativity.exposure import benchmark, women


class ExposureTests(unittest.TestCase):
    def test_lag(self) -> None:
        # @spec SPEC-052#REQ-001 @adr ADR-026#DEC-001
        self.assertEqual(women(list(range(42))), sum(range(7, 18, 2)))
        data = {y: (1000, 20, 10, None, None) for y in range(1900, 1913)}
        data[1911] = (1100, 40, 10, None, None)
        stocks = {y: 100 for y in data}
        stocks[1911] = 300
        # @spec SPEC-052#REQ-002 @adr ADR-026#DEC-002
        result = benchmark(data, stocks, 1901, 1911, 1912)
        self.assertEqual([r["female"] for r in result], [20, 60])
        self.assertEqual([r["crude"] for r in result], [20, 22])
        self.assertEqual(result[1]["repeat"], 20)
