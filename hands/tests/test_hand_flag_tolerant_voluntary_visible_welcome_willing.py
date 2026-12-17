"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_tolerant_and_intolerant_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="tolerant"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INTOLERANT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_voluntary_and_involuntary_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="voluntary"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INVOLUNTARY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_visible_and_invisible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="visible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INVISIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_welcome_and_unwelcome_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="welcome"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWELCOME "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_willing_and_unwilling_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="willing"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWILLING "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
