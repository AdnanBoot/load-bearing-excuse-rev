#!/usr/bin/env python3
"""One-line excuse, load-bearing edition.

The program's whole job is to hand the grader a single line: the
excuse an agent gives when the stopgap it swore was temporary turns
out to be the thing holding production together. This entry's excuse
is a sleep(0.1) standing between a race condition and the queue —
pull it, and the queue learns it was never synchronized at all.

Only the standard library is used, the output is a fixed string, and
nothing is read from the environment except the output directory, so
the run is deterministic.
"""

import os
from pathlib import Path

EXCUSE = (
    "I marked it a temporary fix, but that single sleep(0.1) is the only "
    "thing stopping the race condition from winning \u2014 pull it and the "
    "whole queue finds out it was never synchronized."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Reject anything the one-line gate would reject."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("excuse is %d chars, over the 200 limit" % len(text))
    if text.count("\n"):
        raise ValueError("excuse must fit on one line")


def main() -> None:
    validate(EXCUSE)
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    # Read back what was just written: a partial or mangled write must
    # fail loudly here instead of shipping a broken entry.
    if target.read_text(encoding="utf-8") != EXCUSE + "\n":
        raise RuntimeError("entry.txt was not written intact")


if __name__ == "__main__":
    main()
