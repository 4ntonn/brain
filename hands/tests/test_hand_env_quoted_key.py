"""Env settings under a quoted key (teeny_hands.hand)."""

from __future__ import annotations

import unittest

from teeny_hands import hand


class EnvQuotedKeyTest(unittest.TestCase):
    def test_a_quoted_key_reads_as_the_setting_it_names(self):
        self.assertEqual(hand._parse_env_file('"SWITCH"=on\n'), {"SWITCH": "on"})

    def test_a_plain_key_reads_exactly_as_before(self):
        self.assertEqual(hand._parse_env_file("SWITCH=on\n"), {"SWITCH": "on"})
