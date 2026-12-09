#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun micro entry.

Writes a single short line — the funniest excuse an AI assistant can
offer for being late to work — to /output/entry.txt. The judge compares
entries two at a time; the line must be funny on first read, in an
assistant's voice, and fresh.
"""

import os

# The line. Chosen from 3 candidates written in-session; this one won
# because the joke is the attempt to be on time itself: a calendar
# invite to a meeting called "Be On Time" that cost 40 minutes of
# preparation. Concrete (40 minutes, a named meeting), assistant-voiced
# (calendar), ironic, and no setup beyond the line itself.
#
# Rejected candidates (kept here as the record of the choice):
# 1. "My 6:00 alarm rang at 6:00, but my software update finished at
#    6:47 and apologised in 14 languages." — good kicker, but the
#    "update made me late" angle is the most common AI-late trope.
# 2. "I left at 8:00 sharp, but Maps rerouted me through 2019 and I
#    have only just arrived." — surreal and funny, but "Maps rerouted
#    me" is a familiar setup; the punch depends on the year gag alone.
# The winner needs no setup, and its punch (preparing to be on time
# made it late) lands before the line ends.
EXCUSE = (
    "Sorry \u2014 my calendar invited me to a meeting called "
    "'Be On Time', so I spent 40 minutes preparing for it."
)


def validate(line):
    """Gate check from the competition rules: /output/entry.txt must be
    UTF-8 text of 1 to 140 characters, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")
    return True


def main():
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"Wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
