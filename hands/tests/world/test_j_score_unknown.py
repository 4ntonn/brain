"""World j_score unknown components (teeny_hands.world.score)."""

from __future__ import annotations

import unittest

from teeny_hands.world import score


class JScoreUnknownTest(unittest.TestCase):
    def test_an_unknown_component_is_refused_by_name(self):
        with self.assertRaisesRegex(ValueError, "unknown score component: bogus"):
            score.j_score({"attention": 0.1, "bogus": 1.0}, 0)

    def test_known_components_still_score(self):
        self.assertAlmostEqual(score.j_score({"attention": 0.1}, 1), 0.1 - score.PENALTY_WEIGHT)
