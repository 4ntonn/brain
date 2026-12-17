"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_separable_and_inseparable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="separable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INSEPARABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_curable_and_incurable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="curable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INCURABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_limited_and_unlimited_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="limited"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNLIMITED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_balanced_and_unbalanced_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="balanced"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBALANCED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_grateful_and_ungrateful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="grateful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNGRATEFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
