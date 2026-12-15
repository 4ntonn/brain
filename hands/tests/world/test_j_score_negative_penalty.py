"""World j_score negative penalty counts (teeny_hands.world.score)."""

from __future__ import annotations

import unittest

from teeny_hands.world import score


class JScoreNegativePenaltyTest(unittest.TestCase):
    def test_a_negative_penalty_count_is_refused(self):
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            score.j_score({"attention": 0.1}, -3)

    def test_a_zero_or_positive_count_still_scores(self):
        self.assertAlmostEqual(score.j_score({"attention": 0.1}, 0), 0.1)
        self.assertAlmostEqual(score.j_score({"attention": 0.1}, 2), 0.1 - 2 * score.PENALTY_WEIGHT)
