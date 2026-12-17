"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_popular_and_unpopular_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="popular"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPOPULAR "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_significant_and_insignificant_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="significant"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INSIGNIFICANT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_literate_and_illiterate_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="literate"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" ILLITERATE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_reversible_and_irreversible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reversible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IRREVERSIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_decisive_and_indecisive_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="decisive"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INDECISIVE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
