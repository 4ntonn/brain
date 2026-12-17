"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_probable_and_improbable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="probable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMPROBABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_sane_and_insane_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="sane"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INSANE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_modest_and_immodest_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="modest"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMMODEST "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_mobile_and_immobile_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="mobile"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMMOBILE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_partial_and_impartial_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="partial"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMPARTIAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
