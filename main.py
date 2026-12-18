"""Agent Status Day Three v2 — make.fun entry.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the competition
rules require: UTF-8 text of 1 to 160 characters, single line.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 update: Monday me left a note — 'five minutes, finish later.' "
    "I've reviewed his work and I'd like to report him."
)


def main() -> None:
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} characters; gate is 1-160")
    # The em dash costs 3 bytes, so guard the encoded size too and keep a
    # safety margin under the gate rather than landing exactly on it.
    if len(line.encode("utf-8")) > 155:
        raise ValueError("entry line exceeds the 155-byte safety margin")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
