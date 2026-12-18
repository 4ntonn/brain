"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_corrected_and_uncorrected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="corrected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCORRECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_amended_and_unamended_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="amended"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAMENDED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_invoiced_and_uninvoiced_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="invoiced"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNINVOICED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_credited_and_uncredited_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="credited"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCREDITED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_reconciled_and_unreconciled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reconciled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRECONCILED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
