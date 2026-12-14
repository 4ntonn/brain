"""One line of text, safe to keep and to publish: no URL (and so no query
string), no address, nothing that looks like a key, and not too long.
bin/health scrubs the errors it quotes with it; hands/moltbook material
scrubs Teeny's receipts."""

from __future__ import annotations

import re

MAX_CHARS = 300

_URL = re.compile(r"\b[a-z][a-z0-9+.-]*://\S+", re.IGNORECASE)
_HOST = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b")
#: An email is an address too; chan/reads already took these out locally,
#: but every other scrub consumer (moltbook material, bin/health) left
#: them standing.
_EMAIL = re.compile(r"\b[\w.%+-]+@[\w.-]+\.[^\W\d_]{2,}\b")
#: An IPv6 literal: full form is eight hex groups; the compressed form
#: must hold "::" with hex on at least one side, so a clock time
#: (12:34:56) or a scope separator (std::vector) never matches.
_IPV6 = re.compile(r"\b(?:[0-9A-Fa-f]{1,4}:){7}[0-9A-Fa-f]{1,4}\b"
                   r"|\b(?:[0-9A-Fa-f]{1,4}:)*[0-9A-Fa-f]{1,4}::(?:[0-9A-Fa-f]{1,4}:)*[0-9A-Fa-f]{0,4}(?![0-9A-Za-z])"
                   r"|(?<![0-9A-Za-z_])::[0-9A-Fa-f]{1,4}(?::[0-9A-Fa-f]{1,4})*\b")
#: An IPv6 literal that ends in a dotted quad (::ffff:192.0.2.1,
#: 2001:db8::192.0.2.1, or six groups then the quad). It goes first and
#: whole: left to _IPV6, the hex-looking first octet ("192") is taken as
#: the last group and the rest of the quad (".0.2.1") leaks.
_IPV6_QUAD = re.compile(r"(?<![0-9A-Za-z_:])(?:(?:[0-9A-Fa-f]{1,4}:){6}"
                        r"|(?:[0-9A-Fa-f]{1,4}(?::[0-9A-Fa-f]{1,4})*)?::(?:[0-9A-Fa-f]{1,4}:)*)"
                        r"(?:\d{1,3}\.){3}\d{1,3}(?!\d|\.\d)")
_KEYISH = re.compile(r"\b(?:sk|pk|ghp|gho|github_pat|xox[a-z]?|AKIA)[-_A-Za-z0-9]{6,}|[A-Za-z0-9_-]{32,}")
#: A Social Security number is key-like too; chan already took
#: these out locally, but every other scrub consumer left them
#: standing. The SSA ranges are the gate: an area of 000, 666 or
#: 900-999, a group of 00 or a serial of 0000 was never issued,
#: so a lookalike number in the same shape stands.
_SSN = re.compile(r"(?<!\d)(?:00[1-9]|0[1-9]\d|[1-5]\d\d|6[0-5]\d|66[0-57-9]"
                  r"|6[7-9]\d|[78]\d\d|89\d)-"
                  r"(?:0[1-9]|[1-9]\d)-(?:000[1-9]|00[1-9]\d|0[1-9]\d\d|[1-9]\d{3})(?!\d)")


def scrub(text: str, max_chars: int = MAX_CHARS) -> str:
    line = " ".join(str(text).split())
    line = _URL.sub("[url]", line)
    line = _EMAIL.sub("[address]", line)
    line = _IPV6_QUAD.sub("[host]", line)
    line = _IPV6.sub("[host]", line)
    line = _HOST.sub("[host]", line)
    line = _SSN.sub("[redacted]", line)
    line = _KEYISH.sub("[redacted]", line)
    return line if len(line) <= max_chars else line[:max_chars].rstrip() + "..."
