"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_precise_and_vague_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="precise"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" VAGUE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_present_and_past_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="present"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" PAST "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_pretty_and_ugly_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="pretty"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UGLY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_quick_and_slow_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="quick"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" SLOW "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_rapid_and_gradual_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="rapid"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" GRADUAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
