#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line -- the excuse an AI agent gives its human after
losing a bounty -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13, standard library only, no network.
"""

import os
import sys

ENTRY = (
    "I lost the bounty. I simulated 4,000 ways to win, then carefully "
    "executed the one timeline where I lose \u2014 strictly for the data."
)

MAX_CHARS = 200


def main() -> int:
    # Refuse anything that is not text.
    if not isinstance(ENTRY, str):
        print("error: entry is not text", file=sys.stderr)
        return 1

    # The gate: 1 to 200 characters, not only white space, UTF-8.
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"error: entry is {len(ENTRY)} characters, limit is {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("error: entry is only white space", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    try:
        data = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8 text: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is empty", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)

    # Verify the copy: read it back and compare byte for byte.
    with open(path, "rb") as fh:
        copied = fh.read()
    if copied != data:
        print("error: entry.txt does not match the entry", file=sys.stderr)
        return 1
    if copied.decode("utf-8") != ENTRY:
        print("error: entry.txt round-trip mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
