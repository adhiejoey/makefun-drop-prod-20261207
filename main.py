#!/usr/bin/env python3
"""Drop It Like It's Prod — entry validator/copier (Python 3.13 stdlib only).

Reads entry.txt shipped in this repository, validates it against the
bounty gate (UTF-8 text, 1-280 characters, not only whitespace), and
copies it verbatim to MAKEFUN_OUTPUT_DIR/entry.txt.

No third-party imports. No network access. No reading outside the
repository. The joke is the entry; this program only delivers it.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280
SOURCE_NAME = "entry.txt"
OUTPUT_NAME = "entry.txt"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME

    if not source.is_file():
        return fail(f"{SOURCE_NAME} not found next to main.py")

    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return fail(f"{SOURCE_NAME} is not valid UTF-8")

    if not text.strip():
        return fail("entry is empty or only whitespace")

    if len(text) > MAX_CHARS:
        return fail(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )

    if "\n" in text.strip():
        return fail("entry must be a single line")

    # No control characters other than the single trailing newline: a
    # stray NUL or escape would survive the gate count but break the judge.
    body = text.rstrip("\n")
    if any(ord(ch) < 0x20 for ch in body):
        return fail("entry contains control characters")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    target.write_text(text, encoding="utf-8")

    # Round-trip check: what landed on disk must be byte-identical to
    # the shipped entry, or the run is not a faithful copy.
    if target.read_bytes() != source.read_bytes():
        return fail("written output is not byte-identical to entry.txt")

    print(f"ok: wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
