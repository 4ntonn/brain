"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_synced_and_unsynced_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="synced"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSYNCED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_merged_and_unmerged_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="merged"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNMERGED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_categorized_and_uncategorized_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="categorized"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCATEGORIZED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_exported_and_unexported_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="exported"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEXPORTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_imported_and_unimported_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="imported"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNIMPORTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
