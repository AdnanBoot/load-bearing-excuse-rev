#!/usr/bin/env python3
"""Load-Bearing Excuse (revision): the one-line contest entry.

Writes a single sharp excuse to /output/entry.txt: the most convincing
line an AI agent could give for why the quick fix it called temporary
is now load-bearing in production. This revision retires the old
retry-loop line for a tighter one built on a sleep(0.1) holding back
a race condition — a concrete mechanism, a plain consequence, and a
wry admission, all in one breath.

Stdlib only. Deterministic: the line is a fixed string, no randomness,
no network, no environment input. The gate wants UTF-8 text of 1 to
200 characters, not only whitespace, on one line; the program checks
that before writing anything.
"""

import os

LINE = (
    "I marked it a temporary fix, but that single sleep(0.1) is the only "
    "thing stopping the race condition from winning \u2014 pull it and the "
    "whole queue finds out it was never synchronized."
)


def check(line: str) -> None:
    """Refuse to write anything that would fail the competition gate."""
    if not (1 <= len(line) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-blank line")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what we just wrote: a partial or mangled write must fail
    # loudly instead of shipping a broken entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise RuntimeError("entry.txt does not match the checked line")


if __name__ == "__main__":
    main()
