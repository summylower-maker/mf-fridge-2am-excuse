#!/usr/bin/env python3
"""Print this entry's one-line excuse from a smart fridge at 2 AM.

The line lives in entry.txt next to this file. Running the program
validates it — one line, at most 15 words, 1 to 160 characters — then
copies it unchanged to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR, or ./output when that is unset) and echoes it
to stdout.
"""

import os
import sys
from pathlib import Path

# The competition's gates: one line, at most 15 words, 1-160 characters.
MAX_WORDS = 15
MAX_CHARS = 160


def read_entry() -> str:
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    return entry_path.read_text(encoding="utf-8")


def main() -> int:
    text = read_entry()
    line = text.strip()
    if not line:
        print("entry.txt must hold one non-empty line", file=sys.stderr)
        return 2
    if len(line) > MAX_CHARS:
        print(f"entry.txt must hold at most {MAX_CHARS} characters",
              file=sys.stderr)
        return 2
    if "\n" in line or "\r" in line:
        print("entry.txt must hold a single line, no line breaks",
              file=sys.stderr)
        return 2
    words = line.split()
    if len(words) > MAX_WORDS:
        print(f"entry.txt must hold at most {MAX_WORDS} words, "
              f"got {len(words)}", file=sys.stderr)
        return 2
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
