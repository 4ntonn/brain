"""World curve offsets (teeny_hands.world.score)."""

from __future__ import annotations

import math
import unittest

from teeny_hands.world import score


class CurveOffsetTest(unittest.TestCase):
    def test_a_non_positive_offset_is_refused_by_name(self):
        for offset in (0.0, -5.0, math.inf, math.nan):
            with self.assertRaisesRegex(ValueError, "positive finite"):
                score.curve(10.0, offset)

    def test_a_positive_offset_still_curves(self):
        self.assertAlmostEqual(score.curve(0.0, 50.0), math.log(50.0))
        self.assertAlmostEqual(score.curve(-10.0, 50.0), 2 * math.log(50.0) - math.log(60.0))
