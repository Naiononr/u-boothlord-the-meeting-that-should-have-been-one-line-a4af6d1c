#!/usr/bin/env python3
"""The Meeting That Should Have Been One Line.

Writes the single sentence that could have replaced an entire pointless
meeting to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3, standard library only. Deterministic, no network, no randomness.
"""

import os

# The line: the meeting's only output was scheduling its own sequel.
LINE = "The only thing this meeting decided was that we need another meeting."

OUTPUT_NAME = "entry.txt"


def main() -> None:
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
