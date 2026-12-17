"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_developed_and_undeveloped_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="developed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDEVELOPED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_experienced_and_inexperienced_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="experienced"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INEXPERIENCED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_movable_and_immovable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="movable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMMOVABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_obedient_and_disobedient_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="obedient"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" DISOBEDIENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_precise_and_imprecise_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="precise"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMPRECISE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
