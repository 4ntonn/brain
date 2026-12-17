"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_curious_and_indifferent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="curious"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INDIFFERENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_dark_and_bright_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="dark"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" BRIGHT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_fertile_and_barren_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="fertile"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" BARREN "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_fragile_and_sturdy_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="fragile"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" STURDY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_gloomy_and_cheerful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="gloomy"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" CHEERFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
