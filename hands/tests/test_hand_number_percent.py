"""Percent whole-number settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberPercentTest(unittest.TestCase):
    def test_a_percent_setting_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="50%"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 50)
        with mock.patch.object(hand, "setting", return_value="50"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 50)

    def test_a_fractional_percent_setting_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="50.5%"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 3)
