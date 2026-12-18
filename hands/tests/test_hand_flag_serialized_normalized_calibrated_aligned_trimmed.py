"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_serialized_and_unserialized_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="serialized"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSERIALIZED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_normalized_and_unnormalized_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="normalized"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNNORMALIZED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_calibrated_and_uncalibrated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="calibrated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCALIBRATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_aligned_and_unaligned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="aligned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNALIGNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_trimmed_and_untrimmed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="trimmed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTRIMMED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
