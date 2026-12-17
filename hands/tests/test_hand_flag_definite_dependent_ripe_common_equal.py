"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_definite_and_indefinite_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="definite"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INDEFINITE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_dependent_and_independent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="dependent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INDEPENDENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_ripe_and_unripe_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="ripe"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRIPE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_common_and_uncommon_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="common"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOMMON "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_equal_and_unequal_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="equal"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEQUAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
