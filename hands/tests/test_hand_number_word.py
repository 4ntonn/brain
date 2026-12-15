"""Spelled-out whole-number settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberWordTest(unittest.TestCase):
    def test_a_spelled_out_setting_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="fifty"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 50)
        with mock.patch.object(hand, "setting", return_value="fifty-one"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 51)

    def test_a_non_number_word_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="banana"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 3)
