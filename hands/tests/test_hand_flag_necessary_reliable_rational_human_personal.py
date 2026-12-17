"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_necessary_and_unnecessary_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="necessary"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNNECESSARY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_reliable_and_unreliable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reliable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRELIABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_rational_and_irrational_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="rational"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IRRATIONAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_personal_and_impersonal_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="personal"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMPERSONAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_human_and_inhuman_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="human"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INHUMAN "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
