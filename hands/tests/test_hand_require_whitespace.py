"""Whitespace-only required settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class RequireWhitespaceTest(unittest.TestCase):
    def test_a_whitespace_only_setting_is_refused(self):
        with mock.patch.object(hand, "setting", return_value=" "):
            with self.assertRaises(hand.HandError):
                hand.require("SWITCH")

    def test_a_real_setting_still_reads(self):
        with mock.patch.object(hand, "setting", return_value="on"):
            self.assertEqual(hand.require("SWITCH"), "on")
