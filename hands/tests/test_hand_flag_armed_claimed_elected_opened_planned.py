"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_armed_and_unarmed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="armed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNARMED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_claimed_and_unclaimed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="claimed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCLAIMED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_elected_and_unelected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="elected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNELECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_opened_and_unopened_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="opened"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNOPENED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_planned_and_unplanned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="planned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPLANNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
