"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_simple_and_complicated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="simple"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" COMPLICATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_sincere_and_insincere_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="sincere"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INSINCERE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_sufficient_and_insufficient_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="sufficient"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INSUFFICIENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_suitable_and_unsuitable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="suitable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSUITABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_superior_and_inferior_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="superior"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INFERIOR "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
