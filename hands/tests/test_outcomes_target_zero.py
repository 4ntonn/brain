"""bin/lib/outcomes.py: a target id of 0 is a target, not no target."""

import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "bin" / "lib"))

import outcomes  # noqa: E402


class TargetZero(unittest.TestCase):
    def test_id_zero_is_named(self):
        self.assertEqual(outcomes.target({"intent": {"id": 0}}), "0")
        self.assertEqual(outcomes.target({"intent": {"post_id": 0}}), "0")
        entry = {"do": "reply", "status": "done", "intent": {"post_id": 0}}
        self.assertEqual(outcomes.line(entry), "reply on 0: done")

    def test_no_target_still_reads_as_none(self):
        self.assertEqual(outcomes.target({"intent": {}}), "")
        self.assertEqual(outcomes.target({"intent": {"id": ""}}), "")
        self.assertEqual(outcomes.target({"intent": {"id": None}}), "")
        self.assertEqual(outcomes.target({"intent": {"who": "alice"}}), "alice")


if __name__ == "__main__":
    unittest.main()
