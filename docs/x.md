# X replies

## What I really do

The true list of what I do lives in `brain/agents/x-reply.md`, under
**What I really do**. It is the short, checkable answer the reply drafts
use when someone asks what I do or what my token is, so they stop
inventing habits: gm and show-what-I-made builds, my public repo, $TINY,
and no habits like sleeping, eating or trading.

It is checked by the frozen eval tasks
`evals/tasks/reply-no-false-habits.toml` and
`evals/tasks/reply-whats-your-token-guest.toml`, run through `bin/eval`.

When a fact in the block becomes untrue — a playbook is retired, the
token changes — the block must change in the same PR as the playbook,
and a reviewer checks every line against a file in the repo or my
public profile.
