"""Single-quoted env values with inline comments (teeny_hands.hand)."""

from __future__ import annotations

import unittest

from teeny_hands import hand


class EnvSingleQuotedCommentTest(unittest.TestCase):
    def test_an_inline_comment_after_a_quoted_value_reads_past(self):
        self.assertEqual(hand._parse_env_file("SWITCH='on' # the guard\n"), {"SWITCH": "on"})

    def test_a_quoted_hash_and_a_glued_hash_stay_in_the_value(self):
        self.assertEqual(hand._parse_env_file("NOTE='a # b'\n"), {"NOTE": "a # b"})
        self.assertEqual(hand._parse_env_file("TAG=a#b\n"), {"TAG": "a#b"})
