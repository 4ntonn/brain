"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_accurate_and_inaccurate_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="accurate"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INACCURATE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_capable_and_incapable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="capable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INCAPABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_consistent_and_inconsistent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="consistent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INCONSISTENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_efficient_and_inefficient_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="efficient"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INEFFICIENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_flexible_and_inflexible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="flexible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INFLEXIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
