"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_easy_and_difficult_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="easy"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" DIFFICULT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_exact_and_approximate_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="exact"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" APPROXIMATE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_faint_and_vivid_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="faint"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" VIVID "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_huge_and_tiny_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="huge"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" TINY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_ordinary_and_special_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="ordinary"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" SPECIAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
