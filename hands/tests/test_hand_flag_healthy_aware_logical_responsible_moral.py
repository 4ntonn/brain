"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_healthy_and_unhealthy_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="healthy"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNHEALTHY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_aware_and_unaware_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="aware"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAWARE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_logical_and_illogical_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="logical"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" ILLOGICAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_responsible_and_irresponsible_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="responsible"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IRRESPONSIBLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_moral_and_immoral_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="moral"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" IMMORAL "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
