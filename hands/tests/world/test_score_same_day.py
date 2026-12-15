"""World score daily cap across same-day rows (teeny_hands.world.score)."""

from __future__ import annotations

import unittest

from teeny_hands.world import score


class SameDayCapTest(unittest.TestCase):
    def test_a_same_day_jump_earns_no_daily_cap(self):
        component = score.BY_NAME["attention"]
        got = score.credit([("2026-12-01", 0.0), ("2026-12-01", 10000.0)], component)
        self.assertEqual(got["credit"], 0.0)
        self.assertEqual(got["capped_days"], 1)

    def test_a_next_day_jump_still_earns_one_day_of_cap(self):
        component = score.BY_NAME["attention"]
        got = score.credit([("2026-12-01", 0.0), ("2026-12-02", 10000.0)], component)
        self.assertAlmostEqual(got["credit"], component.daily_cap)
