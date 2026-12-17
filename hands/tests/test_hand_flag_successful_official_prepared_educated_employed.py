"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_successful_and_unsuccessful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="successful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSUCCESSFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_official_and_unofficial_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="official"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNOFFICIAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_prepared_and_unprepared_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="prepared"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPREPARED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_educated_and_uneducated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="educated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEDUCATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_employed_and_unemployed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="employed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEMPLOYED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
