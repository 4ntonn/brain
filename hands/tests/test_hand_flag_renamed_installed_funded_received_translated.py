"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_renamed_and_unrenamed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="renamed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRENAMED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_installed_and_uninstalled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="installed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNINSTALLED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_funded_and_unfunded_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="funded"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFUNDED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_received_and_unreceived_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="received"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRECEIVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_translated_and_untranslated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="translated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTRANSLATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
