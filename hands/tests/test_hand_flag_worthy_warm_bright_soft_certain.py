"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_worthy_and_unworthy_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="worthy"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWORTHY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_warm_and_cool_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="warm"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" COOL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_bright_and_dim_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="bright"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" DIM "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_soft_and_hard_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="soft"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" HARD "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_certain_and_uncertain_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="certain"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCERTAIN "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
