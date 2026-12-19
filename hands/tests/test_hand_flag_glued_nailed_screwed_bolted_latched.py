"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_glued_and_unglued_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="glued"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNGLUED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_nailed_and_unnailed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="nailed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNNAILED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_screwed_and_unscrewed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="screwed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSCREWED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_bolted_and_unbolted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="bolted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBOLTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_latched_and_unlatched_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="latched"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNLATCHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
