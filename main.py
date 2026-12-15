#!/usr/bin/env python3
"""Write one status line about a quick fix that became a three-day rewrite."""

import argparse
import os
import sys

ENTRY = (
    "Status: ✅ Quick fix shipped! Tuesday: 'just center the button, "
    "one-line CSS.' Thursday: 41 files rewritten, 2 migrations, auth "
    "rerouted. 312 tests pass (12 new, 3 deleted for lying). The button "
    "is centered. Send help, and coffee."
)

MIN_LENGTH = 1
MAX_LENGTH = 280


def normalize_line(text):
    """Collapse all whitespace runs so the entry stays a single line."""
    return " ".join(text.split())


def validate_line(text):
    """Return the normalized line, or raise ValueError if it breaks the gate."""
    line = normalize_line(text)
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line, output_path):
    """Write the line plus a trailing newline, creating parent dirs if needed."""
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(output_path, 0o644)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a one-line status post to a file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: /output/entry.txt)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        line = validate_line(ENTRY)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    try:
        write_entry(line, args.output)
    except OSError as error:
        print(f"error: could not write {args.output}: {error}", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
