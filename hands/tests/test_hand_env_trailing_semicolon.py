"""Env values with a trailing semicolon (teeny_hands.hand)."""

from __future__ import annotations

import unittest

from teeny_hands import hand


class EnvTrailingSemicolonTest(unittest.TestCase):
    def test_a_trailing_semicolon_is_not_part_of_the_value(self):
        self.assertEqual(hand._parse_env_file("SWITCH=on;\n"), {"SWITCH": "on"})

    def test_a_plain_value_reads_exactly_as_before(self):
        self.assertEqual(hand._parse_env_file("SWITCH=on\n"), {"SWITCH": "on"})
