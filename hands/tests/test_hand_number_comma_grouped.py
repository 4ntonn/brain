"""Comma-grouped whole-number settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberCommaGroupedTest(unittest.TestCase):
    def test_a_comma_grouped_setting_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="1,000"):
            self.assertEqual(hand.number("CAP", 3, 0, 10000), 1000)
        with mock.patch.object(hand, "setting", return_value="1000"):
            self.assertEqual(hand.number("CAP", 3, 0, 10000), 1000)

    def test_a_misgrouped_setting_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="1,00"):
            self.assertEqual(hand.number("CAP", 3, 0, 10000), 3)
