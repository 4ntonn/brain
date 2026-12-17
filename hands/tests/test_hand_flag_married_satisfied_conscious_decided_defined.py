"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_married_and_unmarried_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="married"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNMARRIED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_satisfied_and_dissatisfied_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="satisfied"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" DISSATISFIED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_conscious_and_unconscious_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="conscious"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCONSCIOUS "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_decided_and_undecided_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="decided"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDECIDED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_defined_and_undefined_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="defined"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDEFINED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
