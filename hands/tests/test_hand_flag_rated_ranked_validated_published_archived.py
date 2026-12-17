"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_rated_and_unrated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="rated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_ranked_and_unranked_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="ranked"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRANKED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_validated_and_unvalidated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="validated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNVALIDATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_published_and_unpublished_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="published"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPUBLISHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_archived_and_unarchived_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="archived"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNARCHIVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
