"""Tab-exported env lines (teeny_hands.hand)."""

from __future__ import annotations

import unittest

from teeny_hands import hand


class EnvExportTabTest(unittest.TestCase):
    def test_a_tab_after_export_reads_the_key(self):
        self.assertEqual(hand._parse_env_file("export\tSWITCH=on\n"), {"SWITCH": "on"})
        self.assertEqual(hand._parse_env_file("export SWITCH=on\n"), {"SWITCH": "on"})

    def test_a_key_named_export_still_reads(self):
        self.assertEqual(hand._parse_env_file("export=on\n"), {"export": "on"})
