"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_reported_and_unreported_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reported"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREPORTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_reviewed_and_unreviewed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reviewed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREVIEWED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_scheduled_and_unscheduled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="scheduled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSCHEDULED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_shipped_and_unshipped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="shipped"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSHIPPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_sorted_and_unsorted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="sorted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSORTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
