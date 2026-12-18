"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_pinned_and_unpinned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="pinned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPINNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_starred_and_unstarred_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="starred"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSTARRED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_watched_and_unwatched_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="watched"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWATCHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_blocked_and_unblocked_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="blocked"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBLOCKED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_followed_and_unfollowed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="followed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFOLLOWED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
