"""Binary whole-number settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberBinaryTest(unittest.TestCase):
    def test_a_binary_setting_reads_as_its_number(self):
        with mock.patch.object(hand, "setting", return_value="0b1010"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 10)
        with mock.patch.object(hand, "setting", return_value="10"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 10)

    def test_an_unreadable_setting_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="0b12"):
            self.assertEqual(hand.number("CAP", 3, 0, 100), 3)
