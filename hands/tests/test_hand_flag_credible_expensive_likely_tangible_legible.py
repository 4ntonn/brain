"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_credible_and_incredible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="credible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INCREDIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_expensive_and_inexpensive_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="expensive"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INEXPENSIVE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_likely_and_unlikely_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="likely"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNLIKELY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_tangible_and_intangible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="tangible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INTANGIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_legible_and_illegible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="legible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" ILLEGIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
