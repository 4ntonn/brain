"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_indexed_and_unindexed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="indexed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNINDEXED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_filtered_and_unfiltered_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="filtered"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFILTERED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_mapped_and_unmapped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="mapped"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNMAPPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_capped_and_uncapped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="capped"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCAPPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_tagged_and_untagged_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="tagged"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTAGGED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
