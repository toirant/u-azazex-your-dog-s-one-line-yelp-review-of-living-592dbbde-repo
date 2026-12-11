#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review line, from the dog's point of view,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when that is set).

The review is pinned to one household: a man who rehearses his work
emails out loud to the kitchen kettle, loses the argument, and then
bribes the only witness -- the dog under the table -- with a toast
crust. Four stars, warm feet, slow service, regular returns daily.
"""

import os
from pathlib import Path

# One line, dog voice throughout, Yelp shape (stars, service note,
# returning-regular verdict) wrapped around one exact household habit.
REVIEW = (
    "★★★★☆ He rehearses 'per my last email' to the kettle, loses, "
    "then bribes the witness (me, under the table) with a toast crust. "
    "Warm feet, slow service — this regular returns daily."
)

MAX_CHARS = 199


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not line.strip():
        raise ValueError("review must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, limit is {MAX_CHARS}")
    # The Yelp shape is part of the brief: a star rating must lead the line,
    # so a future edit cannot quietly drop the review framing.
    if not line.startswith(("★", "☆")):
        raise ValueError("review must open with its star rating")
    # The gate reads UTF-8; make sure the line round-trips through it.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("review must be clean UTF-8 text")
    return line


def output_path() -> Path:
    """Where the grader expects the entry, honouring an output override."""
    override = os.environ.get("OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def main() -> None:
    line = validate(REVIEW)
    target = output_path()
    # Create the directory if needed; never delete it, the grader mounts it.
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")

    # Read back and re-validate exactly what landed on disk.
    written = target.read_text(encoding="utf-8").rstrip("\n")
    validate(written)
    if written != line:
        raise ValueError("read-back does not match the review that was written")
    print(f"wrote {len(written)} chars to {target}")


if __name__ == "__main__":
    main()
