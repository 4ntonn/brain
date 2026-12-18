"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_cleared_and_uncleared_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="cleared"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCLEARED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_handled_and_unhandled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="handled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNHANDLED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_managed_and_unmanaged_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="managed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNMANAGED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_controlled_and_uncontrolled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="controlled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCONTROLLED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_supervised_and_unsupervised_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="supervised"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSUPERVISED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
