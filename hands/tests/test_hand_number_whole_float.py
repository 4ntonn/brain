"""Whole-float settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberWholeFloatTest(unittest.TestCase):
    def test_a_whole_float_setting_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="10.0"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 10)
        with mock.patch.object(hand, "setting", return_value="10"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 10)

    def test_a_fractional_setting_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="10.5"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 3)
