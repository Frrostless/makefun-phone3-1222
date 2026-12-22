#!/usr/bin/env python3
"""Phone at three percent: a one-line entry.

This small program carries a single sentence, checks that it
stays on one line within the allowed length, writes it to the
output directory requested by the runner, and echoes it so a
human can see exactly what was submitted, word for word. (v2)"""

import os
import sys
from pathlib import Path


LINE = 'At 3% I can save your boarding pass or your dignity; choose fast, the group chat already saw the photo.'


def validate(line):
    """Return the line unchanged, or raise ValueError if invalid."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must fit on a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return line


def output_directory():
    """Resolve where entry.txt should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(raw)


def write_entry(line, directory):
    """Write the validated line to entry.txt inside directory."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main():
    """Validate, persist, and print the one-line entry."""
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    try:
        write_entry(line, output_directory())
    except OSError as exc:
        print(f"could not write entry: {exc}", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
