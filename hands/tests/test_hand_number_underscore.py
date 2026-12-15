"""Underscored whole-number settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class NumberUnderscoreTest(unittest.TestCase):
    def test_an_underscored_setting_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="1_000"):
            self.assertEqual(hand.number("CAP", 10, 1, 5000), 10)

    def test_a_plain_setting_still_reads(self):
        with mock.patch.object(hand, "setting", return_value="42"):
            self.assertEqual(hand.number("CAP", 10, 1, 5000), 42)
