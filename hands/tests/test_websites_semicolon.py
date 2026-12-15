"""Website list with semicolon comments (teeny_hands.websites)."""

from __future__ import annotations

import unittest

from teeny_hands import websites


class SemicolonListTest(unittest.TestCase):
    def test_a_semicolon_comment_reads_past(self):
        self.assertEqual(websites.parse("; reviewed hosts\nexample.com ; the docs\nother.example\n"), ["example.com", "other.example"])

    def test_a_semicolon_alone_is_still_an_empty_list(self):
        with self.assertRaises(websites.BadList):
            websites.parse("; nothing here\n")
