import unittest
from unittest.mock import patch

import pandas as pd
import forex_scanner as scanner


def candles(closes):
    return pd.DataFrame({
        "Open": [x - 0.1 for x in closes],
        "High": [x + 0.2 for x in closes],
        "Low": [x - 0.2 for x in closes],
        "Close": closes,
    })


class TestValidStructure(unittest.TestCase):
    def setUp(self):
        self.bull = [10, 11, 12, 11, 10, 9, 10, 11, 13, 14, 15, 14,
                     13, 11, 12, 14, 16, 17]

    def test_candidate_low_not_valid_until_new_high(self):
        self.assertEqual(scanner.detect_structure(candles(self.bull[:16])), "MIXED")
        self.assertEqual(scanner.detect_structure(candles(self.bull)), "BULL")
        self.assertTrue(scanner.valid_structure_events(candles(self.bull))[-1][4])

    def test_opposite_break_invalidates_prior_bull(self):
        self.assertEqual(scanner.detect_structure(candles(self.bull + [10])), "MIXED")

    def test_mirrored_bear(self):
        self.assertEqual(scanner.detect_structure(candles([40-x for x in self.bull])), "BEAR")

    def test_no_average_fallback(self):
        self.assertEqual(scanner.detect_structure(candles(list(range(20, 50)))), "MIXED")

    def test_repeated_body_touches_not_wick_only(self):
        frame = candles([10, 11, 12, 11, 10, 9, 10, 11, 12, 11,
                         10, 9, 10, 11, 12, 11, 10, 9, 10, 11, 10, 9])
        # Ensure bodies qualify even when the average range is elevated.
        frame["Open"] = frame["Close"] - 0.3
        frame["Low"] = frame["Open"] - 0.1
        frame.loc[2, "High"] = 20.0
        zones = scanner.body_reaction_zones(frame)
        self.assertTrue(any(abs(z[1] - 12) < 0.2 for z in zones))
        self.assertFalse(any(abs(z[1] - 20) < 0.2 for z in zones))

    def test_grade_rejects_countertrend_even_with_high_score(self):
        self.assertEqual(scanner.setup_grade(
            "LONG", 3, 35, 35, "BEAR", "BULL", "READY", 100, True), "WATCH")
        self.assertEqual(scanner.setup_grade(
            "LONG", 3, 35, 35, "BULL", "BULL", "READY", 100, False), "WATCH")


if __name__ == "__main__":
    unittest.main()
