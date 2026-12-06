#!/usr/bin/env python3
"""Entry writer for The Excuse You Blurt Out After Wiping Production.

The program writes one chosen excuse line to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (default /output). It uses only
the Python standard library and always writes the same bytes.

The line was picked from five candidates for sounding like a genuine
first-second blurt: the developer misreads the word DELETE as a
promise that the button removes problems, not the database itself.
83 characters, one line, inside the 1-140 gate.
"""

import os

ENTRY = "In my defense, the button just said DELETE \u2014 I thought it meant delete my problems."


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
