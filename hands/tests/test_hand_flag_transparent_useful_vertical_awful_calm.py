"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_transparent_and_opaque_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="transparent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" OPAQUE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_useful_and_useless_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="useful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" USELESS "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_vertical_and_horizontal_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="vertical"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" HORIZONTAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_awful_and_wonderful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="awful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" WONDERFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_calm_and_anxious_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="calm"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" ANXIOUS "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
