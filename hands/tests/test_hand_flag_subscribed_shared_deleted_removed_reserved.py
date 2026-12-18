"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_subscribed_and_unsubscribed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="subscribed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSUBSCRIBED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_shared_and_unshared_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="shared"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSHARED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_deleted_and_undeleted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="deleted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDELETED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_removed_and_unremoved_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="removed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREMOVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_reserved_and_unreserved_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reserved"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRESERVED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
