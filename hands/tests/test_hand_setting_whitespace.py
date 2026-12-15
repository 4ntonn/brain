"""Whitespace-only settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class SettingWhitespaceTest(unittest.TestCase):
    def test_a_whitespace_only_setting_reads_as_unset(self):
        with mock.patch.object(hand, "secrets", return_value={"SWITCH": " "}):
            self.assertEqual(hand.setting("SWITCH", "on"), "on")
            self.assertIsNone(hand.setting("SWITCH"))

    def test_a_real_setting_still_reads(self):
        with mock.patch.object(hand, "secrets", return_value={"SWITCH": "off"}):
            self.assertEqual(hand.setting("SWITCH", "on"), "off")
