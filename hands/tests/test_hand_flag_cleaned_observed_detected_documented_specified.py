"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_cleaned_and_uncleaned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="cleaned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCLEANED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_observed_and_unobserved_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="observed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNOBSERVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_detected_and_undetected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="detected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDETECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_documented_and_undocumented_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="documented"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDOCUMENTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_specified_and_unspecified_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="specified"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSPECIFIED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
