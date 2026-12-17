"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_plentiful_and_scarce_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="plentiful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" SCARCE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_powerful_and_powerless_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="powerful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" POWERLESS "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_proper_and_improper_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="proper"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMPROPER "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_severe_and_mild_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="severe"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" MILD "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_similar_and_dissimilar_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="similar"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" DISSIMILAR "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
