"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_interested_and_uninterested_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="interested"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNINTERESTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_organized_and_disorganized_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="organized"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" DISORGANIZED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_practical_and_impractical_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="practical"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMPRACTICAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_sensible_and_insensible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="sensible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INSENSIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_typical_and_atypical_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="typical"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" ATYPICAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
