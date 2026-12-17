"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_stored_and_unstored_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="stored"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSTORED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_printed_and_unprinted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="printed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPRINTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_scanned_and_unscanned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="scanned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSCANNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_copied_and_uncopied_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="copied"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOPIED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_edited_and_unedited_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="edited"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEDITED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
