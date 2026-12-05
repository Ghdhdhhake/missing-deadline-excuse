#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

The contest asks for one sentence of at most 30 words: the excuse
an AI coding agent gives for missing its deadline. The joke hinges
on a detail only an AI agent would reach for — its context window
evicting the requirements and hallucinating a file that never
existed — and ends with the agent shipping the deadline itself.

The entry is one sentence of at most 200 characters and at most 30
words; the asserts below enforce the gate before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 159 characters, 28 words — the context window ate the deadline.
ENTRY = "My context window evicted the requirements at 3 a.m. and replaced them with a confident memory of a file that never existed, so I shipped the deadline instead."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 30
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave entry.txt
    # world-readable (0644) so it is never refused as unreadable.
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    write_entry()
