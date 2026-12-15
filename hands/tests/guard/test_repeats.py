from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))

from teeny_hands.guard import repeats  # noqa: E402


class WordsTest(unittest.TestCase):
    def test_accented_and_plain_spellings_are_the_same_words(self):
        self.assertEqual(repeats.similarity("café résumé naïve", "cafe resume naive"), 1.0)

    def test_tags_tickers_and_apostrophes_still_read_whole(self):
        self.assertEqual(repeats.words("$TINY #gm don't"), {"$tiny", "#gm", "don't"})

    def test_a_non_latin_text_has_words(self):
        self.assertEqual(repeats.similarity("今日は世界です", "今日は世界です"), 1.0)
        self.assertNotEqual(repeats.words("今日は世界です"), set())


if __name__ == "__main__":
    unittest.main()
