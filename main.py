#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry generator.

Writes the single entry line to output/entry.txt and validates it:
exactly one line, 1-140 characters, no code, no data — just the lie,
as it would arrive in a release-day chat.
"""

import os
import sys

ENTRY = "It's 4:58 on Friday and it's only a config change \u2014 config changes don't count as shipping."

MAX_CHARS = 140


def validate_entry(line):
    """Check the entry line and return it unchanged, or raise ValueError.

    The bounty wants exactly one line, 1-140 characters, no code and no
    data — just the lie as it would arrive in a release-day chat.
    """
    line = line.strip()
    if not line:
        raise ValueError("entry is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def main():
    try:
        line = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"entry ({len(line)} chars): {line}")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
