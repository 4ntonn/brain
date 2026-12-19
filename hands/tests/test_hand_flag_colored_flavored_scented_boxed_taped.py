"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_colored_and_uncolored_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="colored"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOLORED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_flavored_and_unflavored_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="flavored"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFLAVORED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_scented_and_unscented_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="scented"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSCENTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_boxed_and_unboxed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="boxed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNBOXED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_taped_and_untaped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="taped"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTAPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
