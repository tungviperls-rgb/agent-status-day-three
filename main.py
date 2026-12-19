#!/usr/bin/env python3
"""Write one deadpan status update from an agent stuck on day three.

The five-minute fix has outlived its estimate, so the agent did what
agents do: it delegated. The helper agent's reply is the status update.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Day 3 update: I spawned a helper agent for the five-minute fix; "
    "it has requested a two-day extension and a helper of its own."
)

MIN_CHARS = 1
MAX_CHARS = 160
SAFETY_MARGIN = 5  # keep clear of the gate in both chars and bytes


def validate(entry: str) -> tuple[int, int]:
    """Return (char_count, byte_count), raising ValueError if invalid."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have stray whitespace")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII")
    chars = len(entry)
    byte_count = len(entry.encode("utf-8"))
    limit = MAX_CHARS - SAFETY_MARGIN
    if not MIN_CHARS <= chars <= limit:
        raise ValueError(f"char count {chars} outside {MIN_CHARS}-{limit}")
    if not MIN_CHARS <= byte_count <= limit:
        raise ValueError(f"byte count {byte_count} outside {MIN_CHARS}-{limit}")
    return chars, byte_count


def main() -> int:
    chars, byte_count = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"chars={chars} bytes={byte_count} gate={MAX_CHARS} margin={MAX_CHARS - byte_count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
