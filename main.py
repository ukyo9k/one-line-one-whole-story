#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes one complete tiny story in a single line to
/output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3, standard library only.
"""

import os
import sys

ENTRY_LINE = (
    "Mara kept the lighthouse burning for thirty years for a ship that never came, "
    "and the night she finally let it go dark, the harbour lights came on one by one "
    "to guide her home."
)


def validate_entry(line):
    """Check the entry line is a single valid line, 1-240 chars."""
    if not line:
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line with no newline characters")
    if len(line) > 240:
        raise ValueError("entry line must be at most 240 characters")
    return True


def main():
    validate_entry(ENTRY_LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)
    print("Wrote entry to {} ({} chars)".format(entry_path, len(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
