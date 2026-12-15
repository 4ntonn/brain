"""World curve values (teeny_hands.world.score)."""

from __future__ import annotations

import math
import unittest

from teeny_hands.world import score


class CurveFiniteValueTest(unittest.TestCase):
    def test_a_non_finite_value_is_refused_by_name(self):
        for value in (math.inf, -math.inf, math.nan):
            with self.assertRaisesRegex(ValueError, "curve value must be finite"):
                score.curve(value, 50.0)

    def test_a_finite_value_still_curves(self):
        self.assertAlmostEqual(score.curve(0.0, 50.0), math.log(50.0))
