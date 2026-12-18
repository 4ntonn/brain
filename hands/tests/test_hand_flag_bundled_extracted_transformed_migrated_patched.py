"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_bundled_and_unbundled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="bundled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBUNDLED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_extracted_and_unextracted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="extracted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEXTRACTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_transformed_and_untransformed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="transformed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTRANSFORMED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_migrated_and_unmigrated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="migrated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNMIGRATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_patched_and_unpatched_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="patched"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPATCHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
