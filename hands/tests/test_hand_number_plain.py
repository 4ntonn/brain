"""Whole-number settings as plain digits (teeny_hands.hand)."""

from __future__ import annotations

import os
import unittest
from unittest import mock

from teeny_hands import hand


class NumberPlainDigitsTest(unittest.TestCase):
    def test_plain_digits_read_and_clamp(self):
        with mock.patch.object(hand, "setting", return_value=" 42 "):
            self.assertEqual(hand.number("CAP", 7, 0, 100), 42)
        with mock.patch.object(hand, "setting", return_value="-5"):
            self.assertEqual(hand.number("CAP", 7, 0, 100), 0)

    def test_int_spellings_keep_the_default(self):
        for raw in ("1_0", "+5", "5.0", ""):
            with mock.patch.object(hand, "setting", return_value=raw):
                self.assertEqual(hand.number("CAP", 7, 0, 100), 7, msg=repr(raw))
