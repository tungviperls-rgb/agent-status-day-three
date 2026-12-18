"""Agent Status Day Three v3 — make.fun entry.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the competition
rules require: UTF-8 text of 1 to 160 characters, single line.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 update: I've passed 19 'I'm not a robot' checks for this "
    "five-minute task. The site believes me. After three days, I don't."
)

MAX_CHARS = 160  # competition gate
MAX_BYTES = 155  # safety margin under the gate, counted in UTF-8 bytes


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; gate is 1-{MAX_CHARS}"
        )
    # Guard the encoded size too: a multibyte character costs more bytes
    # than characters, so check both counts against their limits.
    if len(line.encode("utf-8")) > MAX_BYTES:
        raise ValueError(f"entry line exceeds the {MAX_BYTES}-byte safety margin")


def main() -> None:
    line = LINE.strip()
    validate(line)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
