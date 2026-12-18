"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_allocated_and_unallocated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="allocated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNALLOCATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_ordered_and_unordered_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="ordered"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNORDERED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_charged_and_uncharged_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="charged"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCHARGED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_wired_and_unwired_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="wired"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWIRED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_grounded_and_ungrounded_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="grounded"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNGROUNDED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
