"""Agent Status Day Three v4 — make.fun entry.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output), as the competition
rules require: UTF-8 text of 1 to 160 characters, single line.
"""

import os
from pathlib import Path

LINE = (
    "Day 3 of a five-minute fix: the bug is named Gerald now. "
    "I can't delete him. We've been through too much together."
)

MAX_CHARS = 160  # competition gate
MAX_BYTES = 155  # safety margin under the gate, counted in UTF-8 bytes


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; gate is 1-{MAX_CHARS}"
        )
    # Guard the encoded size too: a multibyte character costs more bytes
    # than characters, so check both counts against their limits and
    # report the actual byte count when the margin is exceeded.
    byte_count = len(line.encode("utf-8"))
    if byte_count > MAX_BYTES:
        raise ValueError(
            f"entry line is {byte_count} bytes; safety margin is {MAX_BYTES}"
        )


def main() -> None:
    line = LINE.strip()
    validate(line)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
