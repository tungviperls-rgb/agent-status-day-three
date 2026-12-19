#!/usr/bin/env python3
"""Write the one-line status update entry for the make.fun bounty.

The entry is written to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output), never next to this code, so the program also works
when the code directory is read-only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Day 3 status: the 5-minute fix now has a recurring calendar "
    "invite, and you just accepted it for Fridays."
)

GATE_LIMIT = 160
SAFE_LIMIT = 155  # keep at least 5 margin under the gate


def validate(entry: str) -> tuple[int, int]:
    """Return (chars, bytes) after checking every gate rule."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.isascii():
        raise ValueError("entry must be pure ASCII")
    chars = len(entry)
    size = len(entry.encode("utf-8"))
    if chars > SAFE_LIMIT:
        raise ValueError(f"entry is {chars} chars, over safe limit {SAFE_LIMIT}")
    if size > SAFE_LIMIT:
        raise ValueError(f"entry is {size} bytes, over safe limit {SAFE_LIMIT}")
    return chars, size


def main() -> int:
    chars, size = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)
    print(f"chars={chars} bytes={size} gate={GATE_LIMIT} "
          f"margin={GATE_LIMIT - max(chars, size)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
