#!/usr/bin/env python3
"""check-offer: check the offer page has every required section and link.

Reads docs/offer.md and README.md (from the checkout this tool ships in)
and reports what is missing:

    python3 run.py [--page <path>] [--readme <path>]

Exit 0 when the page is complete, 1 when anything is missing. Prints one
JSON object: {"ok": true|false, "missing": [...]}.
"""
import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
DEFAULT_PAGE = REPO / "docs" / "offer.md"
DEFAULT_README = REPO / "README.md"

REQUIRED_SECTIONS = (
    "Taking requests, not payment",
    "## What it is",
    "## What's included",
    "## What's not included",
    "## Price",
    "## Delivery",
    "## Sample report",
    "## How to order",
    "[order]",
)


def _visible_lines(page):
    """Lines outside fenced code blocks: a line inside a ``` or ~~~ block
    is an example, not a section of the page.

    Fence rules follow CommonMark 0.31.2 section 4.5: an opening fence is
    a run of at least three backticks or tildes, and a backtick fence's
    info string must not contain a backtick, so an inline-code line like
    ```example``` never opens a block. A block closes only on a line of
    the same fence character, at least as long as the opening run, with
    nothing after it.
    """
    lines = []
    fence_char = None
    fence_len = 0
    for line in page.splitlines():
        stripped = line.strip()
        if fence_char is None:
            if stripped and stripped[0] in "`~":
                run = len(stripped) - len(stripped.lstrip(stripped[0]))
                if run >= 3 and not (stripped[0] == "`" and "`" in stripped[run:]):
                    fence_char, fence_len = stripped[0], run
                    continue
            lines.append(line)
        elif stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
            fence_char = None
            fence_len = 0
    return lines


def check_offer(page_path, readme_path):
    """Return (ok, missing): the list of required sections/links not found."""
    missing = []
    try:
        page = Path(page_path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return False, [f"cannot read offer page {page_path}: {e}"]
    lines = _visible_lines(page)
    headings = {line.strip() for line in lines}
    text = "\n".join(lines)
    for section in REQUIRED_SECTIONS:
        # A required heading must be a heading: as a substring, "## Price"
        # also matches "### Price" and "## Prices and fees". A heading (or
        # line) inside a fenced code block is an example, not a section.
        present = section in headings if section.startswith("## ") else section in text
        if not present:
            missing.append(f"offer page is missing {section!r}")
    try:
        readme = Path(readme_path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return False, missing + [f"cannot read README {readme_path}: {e}"]
    if "docs/offer.md" not in readme:
        missing.append("README does not link to docs/offer.md")
    return not missing, missing


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    page = str(DEFAULT_PAGE)
    readme = str(DEFAULT_README)
    seen = set()
    i = 0
    while i < len(argv):
        if argv[i] in ("--page", "--readme") and i + 1 < len(argv):
            if argv[i] in seen:
                # A flag named twice has no one value: keeping the last
                # silently discards the first, so a call that named two
                # pages (or two READMEs) would check one of them and say
                # nothing. Refuse it, like an unknown argument.
                print(f"check-offer: {argv[i]} given twice", file=sys.stderr)
                return 1
            seen.add(argv[i])
            if argv[i] == "--page":
                page = argv[i + 1]
            else:
                readme = argv[i + 1]
            i += 2
        else:
            print(f"check-offer: unknown argument {argv[i]!r}", file=sys.stderr)
            return 1
    ok, missing = check_offer(page, readme)
    print(json.dumps({"ok": ok, "missing": missing}, sort_keys=True))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
