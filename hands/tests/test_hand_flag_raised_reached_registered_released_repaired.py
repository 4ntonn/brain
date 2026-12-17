"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_raised_and_unraised_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="raised"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRAISED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_reached_and_unreached_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="reached"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREACHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_registered_and_unregistered_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="registered"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREGISTERED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_released_and_unreleased_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="released"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRELEASED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_repaired_and_unrepaired_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="repaired"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREPAIRED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
