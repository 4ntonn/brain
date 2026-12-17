"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_selected_and_unselected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="selected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSELECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_solved_and_unsolved_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="solved"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSOLVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_treated_and_untreated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="treated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTREATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_wanted_and_unwanted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="wanted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWANTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_approved_and_unapproved_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="approved"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAPPROVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
