"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_graded_and_ungraded_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="graded"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNGRADED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_invited_and_uninvited_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="invited"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNINVITED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_owned_and_unowned_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="owned"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNOWNED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_posted_and_unposted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="posted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPOSTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_priced_and_unpriced_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="priced"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPRICED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
