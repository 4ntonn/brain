"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_predictable_and_unpredictable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="predictable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPREDICTABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_reasonable_and_unreasonable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reasonable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREASONABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_avoidable_and_unavoidable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="avoidable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAVOIDABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_acceptable_and_unacceptable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="acceptable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNACCEPTABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_accessible_and_inaccessible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="accessible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INACCESSIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
