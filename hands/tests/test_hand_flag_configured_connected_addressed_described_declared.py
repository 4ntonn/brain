"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_configured_and_unconfigured_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="configured"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCONFIGURED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_connected_and_unconnected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="connected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCONNECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_addressed_and_unaddressed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="addressed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNADDRESSED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_described_and_undescribed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="described"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDESCRIBED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_declared_and_undeclared_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="declared"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDECLARED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
