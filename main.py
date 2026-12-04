#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes the gate-winning one-sentence excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set), UTF-8, exactly as-is.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my smartwatch declared me legally dead at 7:58, "
    "and my phone spent twenty minutes holding a small, tasteful "
    "memorial service for me."
)


def main() -> int:
    # Gate checks on the constant itself, before any write.
    if not 1 <= len(ENTRY) <= 199:
        print(f"FAIL: entry is {len(ENTRY)} chars, must be 1-199", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("FAIL: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not ENTRY.rstrip().endswith("."):
        print("FAIL: entry must end as one complete sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Self-check: read back and fail hard on any drift.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("FAIL: entry.txt drifted from the winning line", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
