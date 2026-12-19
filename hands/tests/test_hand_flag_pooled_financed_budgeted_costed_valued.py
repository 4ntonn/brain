"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_pooled_and_unpooled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="pooled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPOOLED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_financed_and_unfinanced_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="financed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFINANCED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_budgeted_and_unbudgeted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="budgeted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBUDGETED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_costed_and_uncosted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="costed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOSTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_valued_and_unvalued_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="valued"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNVALUED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
