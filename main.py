#!/usr/bin/env python3
"""One Line, One Excuse - writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13 standard library only. No network access. Deterministic:
the same entry bytes are written on every run.
"""

import os
import sys

ENTRY = (
    "We're delaying the game again because our QA team has spent more "
    "hours playing it than testing it, and we can't get the controllers back."
)

OUTPUT_NAME = "entry.txt"


def gate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, not only whitespace,
    exactly one sentence."""
    if not text or text != text.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if not 1 <= len(text) <= 200:
        raise SystemExit("gate failed: entry must be 1-200 characters")
    if any(ord(c) < 32 for c in text):
        raise SystemExit("gate failed: entry must be a single line of text")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("gate failed: entry must be exactly one sentence")


def main() -> int:
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, OUTPUT_NAME)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(fallback, exist_ok=True)
        path = os.path.join(fallback, OUTPUT_NAME)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
