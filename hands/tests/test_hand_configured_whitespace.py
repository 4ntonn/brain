"""Whitespace-only settings (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class ConfiguredWhitespaceTest(unittest.TestCase):
    def test_a_whitespace_only_setting_is_not_configured(self):
        with mock.patch.object(hand, "_env_file", return_value={"SWITCH": " ", "OTHER": "on"}):
            self.assertFalse(hand.configured("SWITCH"))
            self.assertTrue(hand.configured("OTHER"))
            self.assertFalse(hand.configured("MISSING"))
