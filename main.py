#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief: one line, max 140 chars, the excuse blurted the instant the production database is gone; funniest wins in pairwise judging.
Chosen line (83 chars):
  "In my defense, the button just said DELETE — I thought it meant delete my problems."
"""

import os

ENTRY = "In my defense, the button just said DELETE — I thought it meant delete my problems."


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-140")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
