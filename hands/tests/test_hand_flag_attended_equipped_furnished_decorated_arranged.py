"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_attended_and_unattended_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="attended"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNATTENDED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_equipped_and_unequipped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="equipped"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEQUIPPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_furnished_and_unfurnished_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="furnished"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFURNISHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_decorated_and_undecorated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="decorated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDECORATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_arranged_and_unarranged_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="arranged"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNARRANGED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
