"""Whole-number settings with a trailing unit (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberTrailingUnitTest(unittest.TestCase):
    def test_a_setting_with_a_unit_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="24 items"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 24)
        with mock.patch.object(hand, "setting", return_value="24"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 24)

    def test_a_non_number_word_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="banana"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 3)
