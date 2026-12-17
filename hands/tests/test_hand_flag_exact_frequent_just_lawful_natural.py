"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_exact_and_inexact_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="exact"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INEXACT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_frequent_and_infrequent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="frequent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INFREQUENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_just_and_unjust_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="just"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNJUST "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_lawful_and_unlawful_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="lawful"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNLAWFUL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_natural_and_unnatural_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="natural"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNNATURAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
