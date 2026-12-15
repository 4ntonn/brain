"""Roman-numeral whole-number settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberRomanTest(unittest.TestCase):
    def test_a_roman_setting_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="XII"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 12)
        with mock.patch.object(hand, "setting", return_value="XXIV"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 24)

    def test_a_non_number_word_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="banana"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 3)
