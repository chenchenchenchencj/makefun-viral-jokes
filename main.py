#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

One original one-line joke, written as plain text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). Stdlib only, deterministic, no network.
"""

import os

JOKE = "I asked my AI for a joke, and it said: 'Of course — but first, let me explain why it's funny, in 400 words or less.'"

if not (1 <= len(JOKE) <= 280):
    raise SystemExit("joke must be 1-280 chars")

def emit():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.txt")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    emit()
