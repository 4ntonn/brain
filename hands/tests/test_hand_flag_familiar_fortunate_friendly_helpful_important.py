"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_familiar_and_unfamiliar_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="familiar"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFAMILIAR "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_fortunate_and_unfortunate_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="fortunate"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFORTUNATE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_friendly_and_unfriendly_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="friendly"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFRIENDLY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_helpful_and_unhelpful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="helpful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNHELPFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_important_and_unimportant_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="important"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNIMPORTANT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
