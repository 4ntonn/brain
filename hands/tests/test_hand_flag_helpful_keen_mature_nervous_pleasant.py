"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_helpful_and_harmful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="helpful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" HARMFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_keen_and_reluctant_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="keen"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" RELUCTANT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_mature_and_immature_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="mature"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMMATURE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_nervous_and_relaxed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="nervous"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" RELAXED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_pleasant_and_unpleasant_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="pleasant"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPLEASANT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
