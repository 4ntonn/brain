"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_examined_and_unexamined_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="examined"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEXAMINED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_assessed_and_unassessed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="assessed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNASSESSED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_evaluated_and_unevaluated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="evaluated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEVALUATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_taxed_and_untaxed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="taxed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTAXED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_billed_and_unbilled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="billed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBILLED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
