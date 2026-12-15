"""Lowercase env keys (teeny_hands.hand)."""

from __future__ import annotations

import unittest

from teeny_hands import hand


class EnvLowercaseKeyTest(unittest.TestCase):
    def test_a_lowercase_key_reads_as_the_setting_it_names(self):
        self.assertEqual(hand._parse_env_file("switch=on\n"), {"SWITCH": "on"})
        self.assertEqual(hand._parse_env_file("export switch=on\n"), {"SWITCH": "on"})

    def test_an_uppercase_key_reads_exactly_as_before(self):
        self.assertEqual(hand._parse_env_file("SWITCH=on\n"), {"SWITCH": "on"})
