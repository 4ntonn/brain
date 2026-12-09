"""How Teeny's own X posts and replies landed (docs/hands.md, "x metrics"):
`x_post_metrics`, one row per checkpoint, as moltbook/metrics.py keeps them
for Moltbook.

`refresh` measures each own post, quote and reply of the last WINDOW_DAYS
about CHECKPOINTS hours after it went out (1h, 24h, 72h): likes, replies,
reposts, quotes, impressions and bookmarks. A checkpoint on record is never
fetched again. A run that comes late records one row for the latest
checkpoint due and skips the ones it missed; the row's `at` says when it was
really read.

All the posts due are read in one lookup (`/2/tweets?ids=`), signed as the
account, so X bills them as owned reads ($0.001 a post), at most
MAX_FETCHES a run, newest first. A post X no longer has gets a row with no
numbers, so it is not asked for again at that checkpoint. Reads only, so it
records under DRY_RUN too, as `moltbook metrics refresh` does.
"""

from __future__ import annotations

import sqlite3
from typing import Any

from .. import hand
from . import open_db
from . import posting_rules as rules
from .client import XApi, XError

HOUR = 3600.0
DAY = 86400.0
#: Hours after a post it is measured.
CHECKPOINTS = (1, 24, 72)
#: How far back a post is still measured.
WINDOW_DAYS = 14
#: Posts read per run, at most (one lookup).
MAX_FETCHES = 30
#: What X counts, as model._metrics names it.
COUNTERS = ("likes", "replies", "reposts", "quotes", "impressions", "bookmarks")

SCHEMA = rules.SCHEMA + """
CREATE TABLE IF NOT EXISTS x_post_metrics (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    post_id     TEXT NOT NULL,
    checkpoint  INTEGER NOT NULL,
    at          REAL NOT NULL,
    likes       INTEGER,
    replies     INTEGER,
    reposts     INTEGER,
    quotes      INTEGER,
    impressions INTEGER,
    bookmarks   INTEGER,
    UNIQUE (post_id, checkpoint)
);
CREATE INDEX IF NOT EXISTS x_post_metrics_at ON x_post_metrics (at);
"""

Json = dict[str, Any]


def db() -> sqlite3.Connection:
    conn = open_db(SCHEMA)
    rules.add_tag_columns(conn)
    return conn


def _due(age: float) -> int | None:
    """The latest checkpoint `age` seconds have reached."""
    reached = [c for c in CHECKPOINTS if age >= c * HOUR]
    return reached[-1] if reached else None


def refresh(x: XApi | None = None) -> Json:
    """Measures the posts with a checkpoint due: `recorded` (id, checkpoint),
    `missing` (X no longer has them), `left` (due but past MAX_FETCHES, for
    the next run), and `error` or `rate_limited` when the lookup failed."""
    conn = db()
    try:
        now = hand.now()
        done = {r[0]: int(r[1]) for r in conn.execute("SELECT post_id, max(checkpoint) FROM x_post_metrics GROUP BY post_id")}
        rows = conn.execute(
            "SELECT id, created_at FROM x_posts WHERE created_at >= ? ORDER BY created_at DESC",
            (now - WINDOW_DAYS * DAY,),
        ).fetchall()
        due = []
        for row in rows:
            checkpoint = _due(now - float(row["created_at"]))
            if checkpoint is not None and checkpoint > done.get(row["id"], 0):
                due.append((row["id"], checkpoint))
        out: Json = {"recorded": [], "missing": [], "left": max(0, len(due) - MAX_FETCHES), "rate_limited": False}
        due = due[:MAX_FETCHES]
        if not due:
            return out
        try:
            got = (x or XApi.from_settings()).own_posts([post_id for post_id, _ in due])
        except XError as error:
            if error.status == 429:
                out["rate_limited"] = True
            else:
                out["error"] = str(error)
            return out
        found = {p["id"]: p.get("metrics") or {} for p in got}
        for post_id, checkpoint in due:
            counters = found.get(post_id)
            if counters is None:
                out["missing"].append(post_id)
                values: list[Any] = [None] * len(COUNTERS)
            else:
                values = [counters.get(name) for name in COUNTERS]
            conn.execute(
                f"INSERT OR IGNORE INTO x_post_metrics (post_id, checkpoint, at, {', '.join(COUNTERS)})"
                f" VALUES (?, ?, ?, {', '.join('?' * len(COUNTERS))})",
                (post_id, checkpoint, now, *values),
            )
            if counters is not None:
                out["recorded"].append({"id": post_id, "checkpoint": checkpoint})
    finally:
        conn.close()
    return out


def _thread_head_sql(conn: sqlite3.Connection) -> str:
    """The extra filter the `post` lane adds: a thread head is stored as
    kind `post`, but it is not a standalone original — only its
    continuations name it through `thread_of`. A ledger that predates the
    `thread_of` column has no heads to name, so the filter is skipped and
    the listing still runs there instead of failing on a missing column."""
    if any(row[1] == "thread_of" for row in conn.execute("PRAGMA table_info(x_posts)")):
        return " AND NOT EXISTS (SELECT 1 FROM x_posts c WHERE c.thread_of = p.id)"
    return ""


def listing(days: int = 7, fmt: str | None = None, kind: str | None = None) -> Json:
    """The latest row of each own post measured in the last `days`, newest
    post first, with its kind, format and the first 120 characters. `fmt`
    keeps only the posts made in that format (a playbook asking "did my
    reveal ever go out?" reads a long window without every reply); `kind`
    keeps only the rows of that kind (a playbook asking for one original
    reads no reply or thread row, so a busy two days stays inside its
    input share) — with the lane's meaning, not the stored one: a studio
    original is stored as kind `quote` with producer `studio`, and the post
    lane counts it as an original (posting_rules.LANE_ROWS), so `kind`
    `post` keeps it and `quote` skips it. A thread head is stored as kind
    `post` too, but the post lane skips it as well: a head is not a
    standalone original, and only its continuations name it through
    `thread_of` — so `kind` `post` keeps only posts no other ledger row
    names as a head. A ledger that predates the `thread_of` column has no
    such rows to check, so the listing still runs there without the filter.
    Each row also carries
    `created_iso`, the post's `created_at` as an ISO date, so a playbook
    judging a post by when it went out reads a date, not a raw epoch."""
    kind_sql, kind_params = "", []
    if kind == "post":
        kind_sql = " AND (p.kind = 'post' OR (p.kind = 'quote' AND p.producer = 'studio'))"
    elif kind == "quote":
        kind_sql = " AND (p.kind = 'quote' AND p.producer IS NOT 'studio')"
    elif kind:
        kind_sql = " AND p.kind = ?"
        kind_params = [kind]
    conn = db()
    if kind == "post":
        # A thread head is stored as kind `post`, but it is not a standalone
        # original: keep it out of the post lane with the continuations.
        kind_sql += _thread_head_sql(conn)
    try:
        rows = conn.execute(
            f"SELECT m.post_id, m.checkpoint, m.at, {', '.join('m.' + c for c in COUNTERS)},"
            "       p.kind, p.format, p.experiment, substr(p.text, 1, 120) AS text, p.created_at"
            " FROM x_post_metrics m"
            " JOIN (SELECT post_id, max(checkpoint) AS checkpoint FROM x_post_metrics GROUP BY post_id) newest"
            "   USING (post_id, checkpoint)"
            " JOIN x_posts p ON p.id = m.post_id"
            " WHERE m.at >= ?" + (" AND p.format = ?" if fmt else "") + kind_sql
            + " ORDER BY p.created_at DESC",
            (hand.now() - days * DAY, *([fmt] if fmt else []), *kind_params),
        ).fetchall()
    finally:
        conn.close()
    out = []
    for row in rows:
        item = {k: row[k] for k in row.keys() if row[k] is not None}
        if row["created_at"] is not None:
            item["created_iso"] = rules.iso(float(row["created_at"]))
        out.append(item)
    return {"days": days, **({"format": fmt} if fmt else {}), **({"kind": kind} if kind else {}),
            "metrics": out}
