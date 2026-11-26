#!/usr/bin/env python3
"""The Meeting That Should Have Been One Line.

Writes the single sentence that could have replaced an entire pointless
meeting to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3, standard library only. Deterministic, no network, no randomness.
"""

import os

# The line. Revision note: v1 was "The only thing this meeting decided was
# that we need another meeting." — true, but abstract; it never named the
# cost. The new line names the wasted hour (concrete, relatable to anyone
# who has sat through one), states the kill plainly ("deciding nothing"),
# and lands the sting in the tail: the sequel meeting exists to do the very
# thing this one failed to do. Judged stronger on the brief's order:
# kills outright, relatable, joke with a turn, stands alone.
LINE = "We spent an hour deciding nothing, then scheduled another meeting to decide it."

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 200


def validate(line: str) -> None:
    """Gate checks, mirroring the sealed scorer: 1-200 chars, not only
    whitespace, a single line."""
    if not line.strip():
        raise ValueError("line is blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
