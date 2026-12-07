"""hands/reddit's ledger when the desk settles a task: the permalink of what
Teeny wrote, failures freeing the caps, and a settle that fails never
breaking the desk."""

from __future__ import annotations

import json

from teeny_hands.reddit import actions, ledger
from teeny_hands.tasks import queue

from .support import COMMENT, DAY, T0, THREAD, Scratch


class SettleTest(Scratch):
    def setUp(self) -> None:
        super().setUp()
        self.ready()

    def test_an_ok_write_records_its_permalink_as_teenys_own(self):
        out = actions.comment({"thread": THREAD, "body": "a comment"})
        settled = self.finish(out["task_id"], reddit={"permalink": COMMENT})
        self.assertEqual(settled["reddit"], {"rows": 1, "status": "done", "seen": 0,
                                             "permalink": "https://old.reddit.com/r/AI_Agents/comments/abc123/_/def456/"})
        [row] = self.rows()
        self.assertEqual((row["status"], row["own"]), ("done", "t1_def456"))
        self.assertIsNotNone(row["settled_at"])

    def test_a_bad_permalink_is_left_out_not_raised(self):
        out = actions.comment({"thread": THREAD, "body": "a comment"})
        settled = self.finish(out["task_id"], reddit={"permalink": "https://example.com/x"})
        self.assertEqual(settled["reddit"]["permalink_refused"], "https://example.com/x")
        self.assertEqual(self.rows()[0]["status"], "done")

    def test_a_failed_task_marks_its_rows_failed(self):
        self.seen(THREAD)
        self.seen(COMMENT)
        out = actions.upvote({"targets": [THREAD, COMMENT]})
        self.finish(out["task_id"], "needs_human", "reddit said: you are doing that too much")
        self.assertEqual([r["status"] for r in self.rows()], ["failed", "failed"])
        # A failed vote may be tried again.
        actions.upvote({"targets": [THREAD]})

    def test_a_report_object_only_goes_with_a_reddit_task(self):
        from teeny_hands import hand

        tid = queue.add({"goal": "g", "start_url": "https://github.com/x", "done_when": "d"}, source="operator")["task_id"]
        queue.next_task()
        with self.assertRaises(hand.HandError):
            queue.done({"task_id": tid, "outcome": "ok", "notes": "n", "reddit": {"permalink": COMMENT}})

    def test_a_malformed_age_days_is_left_out_not_a_crash(self):
        # The same malformed-number family #951 fixed for karma: float() of
        # a huge int raises OverflowError, and float("inf") would be stored
        # as an age no rule can ever use. Both are left out instead.
        from teeny_hands.reddit import rules

        def row() -> dict:
            conn = rules.db()
            try:
                return dict(conn.execute("SELECT * FROM reddit_account WHERE handle = 'teenydroid'").fetchone())
            finally:
                conn.close()

        def age_days() -> float | None:
            return row()["age_days"]

        def checked_at() -> float:
            return row()["checked_at"]

        self.assertEqual(age_days(), 30)
        # Time moves on so a checked_at the settle rewrites is visible.
        self.at(T0 + 5 * DAY)
        for i, bad in enumerate((10**400, float("inf"), -1, "thirty")):
            thread = f"https://www.reddit.com/r/AI_Agents/comments/abc12{i}/how_do_you_retry_tool_calls/"
            out = actions.comment({"thread": thread, "body": "a comment"})
            settled = self.finish(out["task_id"], reddit={"handle": "teenydroid", "age_days": bad})
            self.assertEqual(settled["reddit"]["status"], "done")
            self.assertEqual(self.rows()[-1]["status"], "done")
            # A report whose only account field is a malformed age is a
            # true no-op: the stored age stays, and checked_at stays too,
            # so the extrapolation in rules.account() is not reset.
            self.assertNotIn("account", settled["reddit"])
            self.assertEqual(age_days(), 30)
            self.assertEqual(checked_at(), T0)

    def test_a_malformed_age_for_a_new_handle_inserts_no_row(self):
        from teeny_hands.reddit import rules

        out = actions.comment({"thread": "https://www.reddit.com/r/AI_Agents/comments/abc129/how_do_you_retry_tool_calls/",
                               "body": "a comment"})
        settled = self.finish(out["task_id"], reddit={"handle": "brandnew", "age_days": 10**400})
        self.assertEqual(settled["reddit"]["status"], "done")
        self.assertNotIn("account", settled["reddit"])
        conn = rules.db()
        try:
            self.assertIsNone(conn.execute("SELECT * FROM reddit_account WHERE handle = 'brandnew'").fetchone())
        finally:
            conn.close()

    def test_a_karma_only_report_keeps_the_old_checked_at(self):
        # A report that brings karma but no usable age must not move
        # checked_at: rules.account() extrapolates age_days from that
        # timestamp, so moving it would fall back to the stale stored age.
        from teeny_hands.reddit import rules

        conn = rules.db()
        # A stored age older than the signup age, so the extrapolation is
        # the only thing that can tell the two apart.
        conn.execute("UPDATE reddit_account SET age_days = 40 WHERE handle = 'teenydroid'")
        conn.close()
        self.at(T0 + 5 * DAY)
        out = actions.comment({"thread": "https://www.reddit.com/r/AI_Agents/comments/abc129/how_do_you_retry_tool_calls/",
                               "body": "a comment"})
        settled = self.finish(out["task_id"], reddit={"handle": "teenydroid", "karma": {"post": 9, "comment": 130}})
        self.assertTrue(settled["reddit"]["account"])
        conn = rules.db()
        try:
            row = dict(conn.execute("SELECT * FROM reddit_account WHERE handle = 'teenydroid'").fetchone())
        finally:
            conn.close()
        self.assertEqual((row["karma_post"], row["karma_comment"]), (9, 130))
        self.assertEqual(row["age_days"], 40)
        self.assertEqual(row["checked_at"], T0)
        self.assertEqual(rules.account()["age_days"], 45.0)

    def test_a_stored_infinite_age_is_ignored_when_read(self):
        # Rows the old code wrote with age_days inf are never cleared by a
        # later report, so the read has to ignore them: the account falls
        # back to the signup age, and the JSON stays valid.
        from teeny_hands.reddit import rules

        conn = rules.db()
        conn.execute("UPDATE reddit_account SET age_days = ? WHERE handle = 'teenydroid'", (float("inf"),))
        conn.close()
        found = rules.account()
        self.assertEqual(found["age_days"], 30.0)
        self.assertNotIn("Infinity", json.dumps(found))

    def test_a_settle_that_fails_never_breaks_the_desk(self):
        out = actions.comment({"thread": THREAD, "body": "a comment"})

        def broken(*_a, **_k):
            raise RuntimeError("the ledger is gone")

        real = queue._reddit_settle
        queue._reddit_settle = broken
        self.addCleanup(setattr, queue, "_reddit_settle", real)
        settled = self.finish(out["task_id"], reddit={"permalink": COMMENT})
        self.assertEqual(settled["status"], "ok")
        self.assertNotIn("reddit", settled)
        # The row is closed from the task's own status on the next look.
        conn = __import__("teeny_hands.reddit.rules", fromlist=["db"]).db()
        try:
            self.assertEqual(ledger.sync(conn), 1)
        finally:
            conn.close()
        self.assertEqual(self.rows()[0]["status"], "done")
