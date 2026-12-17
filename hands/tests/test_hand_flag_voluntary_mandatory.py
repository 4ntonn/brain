"""Switch settings spelled voluntary/mandatory (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagVoluntaryMandatoryTest(unittest.TestCase):
    def test_voluntary_and_mandatory_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="voluntary"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" MANDATORY "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
