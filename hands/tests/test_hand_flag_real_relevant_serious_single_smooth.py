"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_real_and_fake_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="real"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" FAKE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_relevant_and_irrelevant_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="relevant"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IRRELEVANT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_serious_and_playful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="serious"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" PLAYFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_single_and_married_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="single"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" MARRIED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_smooth_and_coarse_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="smooth"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" COARSE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
