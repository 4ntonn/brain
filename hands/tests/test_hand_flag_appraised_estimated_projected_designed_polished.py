"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_appraised_and_unappraised_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="appraised"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAPPRAISED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_estimated_and_unestimated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="estimated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNESTIMATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_projected_and_unprojected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="projected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPROJECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_designed_and_undesigned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="designed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDESIGNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_polished_and_unpolished_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="polished"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPOLISHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
