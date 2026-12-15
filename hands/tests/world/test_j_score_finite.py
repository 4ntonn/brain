"""World j_score finite inputs (teeny_hands.world.score)."""

from __future__ import annotations

import math
import unittest

from teeny_hands.world import score


class JScoreFiniteTest(unittest.TestCase):
    def test_a_non_finite_credit_or_penalty_is_refused(self):
        with self.assertRaisesRegex(ValueError, "credit for attention"):
            score.j_score({"attention": math.nan}, 0)
        with self.assertRaisesRegex(ValueError, "penalty_events"):
            score.j_score({"attention": 0.1}, math.inf)

    def test_finite_inputs_still_score(self):
        self.assertAlmostEqual(score.j_score({"attention": 0.1}, 2), 0.1 - 2 * score.PENALTY_WEIGHT)
