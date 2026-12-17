"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_assigned_and_unassigned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="assigned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNASSIGNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_attached_and_unattached_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="attached"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNATTACHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_booked_and_unbooked_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="booked"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBOOKED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_delivered_and_undelivered_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="delivered"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDELIVERED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_earned_and_unearned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="earned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEARNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
