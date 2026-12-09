#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Builds a single 176-character story line and writes it, exactly as-is,
to entry.txt inside the output directory.

Rules the entry must satisfy:
  * exactly one line (no embedded newlines),
  * 1-240 characters long,
  * ends with a full stop,
  * carries a subject and a turn: a setup clause, then a pivot clause.

Only the Python standard library is used.
"""

from __future__ import annotations

import os
import sys

# --- the story -----------------------------------------------------------
# Written as a list of clauses so the sentence is assembled, not pasted
# as one opaque blob; the joined result is the entry, verbatim.

_SETUP = "Mara kept the lighthouse burning for thirty years"
_SETUP_TAIL = "for a ship that never came"
_TURN = "the night she finally let it go dark"
_RESOLUTION = "the harbour lights came on one by one to guide her home"

MIN_LEN = 1
MAX_LEN = 240


def assemble_story() -> str:
    """Join the clauses into the single story line."""
    first_half = f"{_SETUP} {_SETUP_TAIL}"
    second_half = f"{_TURN}, {_RESOLUTION}"
    return f"{first_half}, and {second_half}."


def is_single_sentence(line: str) -> bool:
    """One line, one whole story: exactly one sentence.

    The only sentence-terminating period is the final character; no
    question/exclamation marks and no mid-line period may sneak in.
    """
    if not line.endswith("."):
        return False
    body = line[:-1]
    return "." not in body and "?" not in body and "!" not in body


def has_subject_and_turn(line: str) -> bool:
    """A whole story needs a subject doing something, then a pivot.

    The pivot is marked by a comma-separated clause after the setup,
    and the line must close with a full stop.
    """
    if not line.endswith("."):
        return False
    clauses = [c.strip() for c in line[:-1].split(",")]
    if len(clauses) < 2:
        return False
    return all(clauses)


def validate_entry(line: str) -> list[str]:
    """Return a list of problems with the line; empty means it is valid."""
    problems: list[str] = []
    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        problems.append(
            f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(line)}"
        )
    if not has_subject_and_turn(line):
        problems.append("entry needs a subject and a turn, ending in a period")
    if not is_single_sentence(line):
        problems.append("entry must be exactly one sentence")
    return problems


def resolve_output_dir() -> str:
    """Honour $OUTPUT_DIR when set, otherwise use /output."""
    return os.environ.get("OUTPUT_DIR", "/output")


def write_entry(line: str, out_dir: str) -> str:
    """Write the line to entry.txt inside out_dir (no trailing newline).

    The output folder itself is never created, removed or recreated here;
    it is expected to exist (the harness provides it).
    """
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return path


def main(argv: list[str] | None = None) -> int:
    line = assemble_story()
    problems = validate_entry(line)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    path = write_entry(line, out_dir)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
