"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_prudent_and_imprudent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="prudent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMPRUDENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_discreet_and_indiscreet_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="discreet"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INDISCREET "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_decent_and_indecent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="decent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INDECENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_distinct_and_indistinct_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="distinct"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INDISTINCT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_eligible_and_ineligible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="eligible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INELIGIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
