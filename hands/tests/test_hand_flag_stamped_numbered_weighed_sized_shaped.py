"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_stamped_and_unstamped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="stamped"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSTAMPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_numbered_and_unnumbered_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="numbered"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNNUMBERED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_weighed_and_unweighed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="weighed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWEIGHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_sized_and_unsized_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="sized"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSIZED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_shaped_and_unshaped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="shaped"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSHAPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
