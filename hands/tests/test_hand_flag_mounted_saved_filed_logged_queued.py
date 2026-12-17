"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_mounted_and_unmounted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="mounted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNMOUNTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_saved_and_unsaved_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="saved"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSAVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_filed_and_unfiled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="filed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFILED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_logged_and_unlogged_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="logged"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNLOGGED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_queued_and_unqueued_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="queued"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNQUEUED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
