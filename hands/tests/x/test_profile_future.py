"""X profile read_at in the future (teeny_hands.x.profile)."""

from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

from teeny_hands.x import profile

SETTINGS = {"X_API_KEY": "k", "X_API_SECRET": "s", "X_ACCESS_TOKEN": "t",
            "X_ACCESS_TOKEN_SECRET": "ts", "X_BOT_USERNAME": "teeny"}


class FutureReadAtTest(unittest.TestCase):
    def test_a_future_read_at_warns_instead_of_passing_fresh(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "state.db"
            conn = sqlite3.connect(db)
            profile.remember(conn, "teeny", {"id": "1", "name": "Teeny",
                                             "description": "an AI agent, run by @operator"}, 200000.0)
            conn.commit(); conn.close()
            status, detail = profile.check(db, SETTINGS, now=100000.0)
            self.assertEqual(status, "warn")
            self.assertIn("future", detail)
