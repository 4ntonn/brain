"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_protected_and_unprotected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="protected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPROTECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_guarded_and_unguarded_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="guarded"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNGUARDED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_monitored_and_unmonitored_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="monitored"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNMONITORED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_audited_and_unaudited_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="audited"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAUDITED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_inspected_and_uninspected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="inspected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNINSPECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
