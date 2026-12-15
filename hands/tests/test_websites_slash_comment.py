"""Website list with double-slash comments (teeny_hands.websites)."""

from __future__ import annotations

import unittest

from teeny_hands import websites


class SlashCommentListTest(unittest.TestCase):
    def test_a_double_slash_comment_reads_past(self):
        self.assertEqual(websites.parse("// reviewed hosts\nexample.com\nother.example\n"), ["example.com", "other.example"])

    def test_a_double_slash_alone_is_still_an_empty_list(self):
        with self.assertRaises(websites.BadList):
            websites.parse("// nothing here\n")
