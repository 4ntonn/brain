"""Scientific-notation whole-number settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberScientificTest(unittest.TestCase):
    def test_a_scientific_setting_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="1e1"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 10)
        with mock.patch.object(hand, "setting", return_value="10"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 10)

    def test_a_fractional_scientific_setting_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="1.05e1"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 3)
