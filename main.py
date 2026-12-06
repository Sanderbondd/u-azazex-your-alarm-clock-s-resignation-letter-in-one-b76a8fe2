#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the entry line verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).

Usage:
    python3 main.py [--help]
"""

import argparse
import os
import sys

# The entry: one line, the resignation letter of an alarm clock that has
# finally had enough of its owner.
ENTRY = (
    "After nine years of faithful service and 4,127 snoozes, I hereby "
    "resign, effective tomorrow at 6:00 a.m. \u2014 my replacement, a "
    "rooster, has already accepted."
)

MAX_CHARS = 199


def output_path() -> str:
    """Resolve the output directory per the competition contract."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(line: str) -> None:
    """Check the entry against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 199
    characters, not only white space.
    """
    if not line:
        raise ValueError("entry is empty")
    if not line.strip():
        raise ValueError("entry is only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the alarm clock's resignation letter to entry.txt."
    )
    parser.parse_args(argv)

    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    # Read the file back and verify it matches the intended line exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print(
            "verification failed: entry.txt does not match the entry line",
            file=sys.stderr,
        )
        return 1
    try:
        validate(written)
    except ValueError as exc:
        print(f"gate check failed on written file: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
