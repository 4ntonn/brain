"""Lab tags experiment id as a whole float (teeny_hands.tags)."""

from __future__ import annotations

import unittest

from teeny_hands import hand, tags


class ExperimentFloatTest(unittest.TestCase):
    def test_a_whole_float_experiment_id_reads_as_that_id(self):
        rest, got = tags.split({"experiment": 2.0, "text": "hi"})
        self.assertEqual(got["experiment"], 2)
        self.assertEqual(rest, {"text": "hi"})

    def test_a_fractional_or_huge_float_is_refused(self):
        for value in (2.5, float("nan"), float("inf"), 1e30):
            with self.assertRaises(hand.HandError, msg=repr(value)):
                tags.split({"experiment": value})
