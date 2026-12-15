"""World engaged_weight unknown kinds (teeny_hands.world.score)."""

from __future__ import annotations

import unittest

from teeny_hands.world import score


class EngagedWeightUnknownTest(unittest.TestCase):
    def test_an_unknown_kind_is_refused_by_name(self):
        with self.assertRaisesRegex(ValueError, "unknown engaged kind: bogus"):
            score.engaged_weight("bogus", False)

    def test_known_kinds_still_weigh(self):
        self.assertEqual(score.engaged_weight("human", False), score.ENGAGED_WEIGHTS["human"])
        self.assertEqual(score.engaged_weight("human", True), score.ENGAGED_WEIGHTS["human"] * score.FIRST_CONTACT_FACTOR)
